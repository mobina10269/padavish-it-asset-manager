from django.db import transaction
from openpyxl import load_workbook
from .models import Asset


def _normalise_header(value):
    value = "" if value is None else str(value).strip()
    value = value.replace("ي", "ی").replace("ك", "ک")
    value = value.replace("\u200c", "").replace("\u200f", "").replace("\ufeff", "")
    value = value.lower()
    for char in (" ", "\t", "\n", "\r", "-", "_", "ـ", "(", ")", "[", "]"):
        value = value.replace(char, "")
    return value


_HEADER_ALIASES = {
    "نام": "first_name",
    "نامخانوادگی": "last_name",
    "کدپرسنلی": "personnel_code",
    "شمارهپرسنلی": "personnel_code",
    "کدملی": "national_id",
    "نامسیستم": "system_name",
    "نامکاربر": "username",
    "آدرسip": "ip_address",
    "آدرسآیپی": "ip_address",
    "آیپی": "ip_address",
    "ip": "ip_address",
    "آدرسmac": "mac_address",
    "سیستمعامل": "operating_system",
    "نسخهسیستمعامل": "os_version",
    "سازنده": "manufacturer",
    "مدل": "model",
    "پردازنده": "processor",
    "ramgb": "ram_gb",
    "ram": "ram_gb",
    "رم": "ram_gb",
    "فضایذخیرهسازیgb": "storage_gb",
    "فضایذخیرهسازی": "storage_gb",
    "ذخیرهسازی": "storage_gb",
    "نامآنتیویروس": "antivirus_name",
    "نسخهآنتیویروس": "antivirus_version",
    "آخرینمشاهده": "last_seen",
    "آخرینبهروزرسانی": "last_update",
    "آخرینبروزرسانی": "last_update",
    "واحدسازمانی": "organizational_unit",
    "منبعداد‌ه": "data_source",
    "منبعداداده": "data_source",
}


def _cell_text(value):
    if value is None:
        return ""
    if hasattr(value, "strftime"):
        try:
            return value.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            pass
    return str(value).strip()


def _find_header_row(ws, scan_limit=15):
    best_row = None
    best_mapping = {}
    best_score = 0

    for row_number, row in enumerate(
        ws.iter_rows(min_row=1, max_row=min(ws.max_row or 1, scan_limit), values_only=True),
        start=1,
    ):
        mapping = {}
        for column_index, value in enumerate(row):
            field = _HEADER_ALIASES.get(_normalise_header(value))
            if field:
                mapping[column_index] = field

        if len(mapping) > best_score:
            best_row = row_number
            best_mapping = mapping
            best_score = len(mapping)

    if best_row is None or best_score < 3:
        raise ValueError(
            "ردیف عنوان ستون‌ها پیدا نشد. عنوان‌ها باید شامل حداقل سه ستون شناخته‌شده باشند."
        )

    return best_row, best_mapping


def import_workbook(file_or_path, replace=False):
    wb = load_workbook(file_or_path, data_only=True, read_only=True)
    try:
        ws = wb.active
        header_row_number, mapping = _find_header_row(ws)

        # Read and validate the data before changing the database.
        prepared_rows = []
        source_headers = [
            _cell_text(value)
            for value in next(
                ws.iter_rows(
                    min_row=header_row_number,
                    max_row=header_row_number,
                    values_only=True,
                )
            )
        ]

        for row in ws.iter_rows(min_row=header_row_number + 1, values_only=True):
            data = {}
            raw = {}

            for index, value in enumerate(row):
                if index >= len(source_headers):
                    continue
                cell_value = _cell_text(value)
                if cell_value:
                    header = source_headers[index] or f"ستون {index + 1}"
                    raw[header] = cell_value

                field = mapping.get(index)
                if field and cell_value:
                    data[field] = cell_value

            # Ignore completely empty rows and rows containing no mapped asset data.
            if not data:
                continue

            # A row number or unrelated note alone must never create an empty asset.
            meaningful_fields = {
                "first_name", "last_name", "personnel_code", "national_id",
                "system_name", "username", "ip_address", "operating_system",
                "os_version", "model", "processor", "ram_gb", "storage_gb",
                "antivirus_name", "antivirus_version", "last_seen", "last_update",
            }
            if not any(data.get(field) for field in meaningful_fields):
                continue

            mac = data.get("mac_address", "")
            antivirus = data.get("antivirus_name", "")
            model = data.get("model", "")
            needs_review = bool(
                (mac and len(mac.replace("-", "").replace(":", "").strip()) not in (12, 17))
                or (antivirus and ("xlsx" in antivirus.lower() or "detail" in antivirus.lower()))
                or model.lower() in ("allow usb", "open usb")
                or (not data.get("system_name") and not data.get("ip_address"))
                or any(not str(data.get(field, "") or "").strip() for field in ("first_name", "last_name", "personnel_code", "ip_address"))
            )

            prepared_rows.append((data, raw, needs_review))

        if not prepared_rows:
            raise ValueError(
                "هیچ ردیف دارای اطلاعات قابل شناسایی پیدا نشد؛ دیتابیس تغییر نکرد."
            )

        with transaction.atomic():
            if replace:
                Asset.objects.all().delete()

            for data, raw, needs_review in prepared_rows:
                Asset.objects.create(
                    **data,
                    source_values=raw,
                    needs_review=needs_review,
                )

        return len(prepared_rows)
    finally:
        wb.close()
