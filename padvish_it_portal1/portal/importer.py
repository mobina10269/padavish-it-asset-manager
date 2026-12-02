from openpyxl import load_workbook
from .models import Asset

HEADERS = {
    "نام":"first_name", "نام خانوادگی":"last_name",
    "کد پرسنلی":"personnel_code", "شماره پرسنلی":"personnel_code", "کد ملی":"national_id",
    "نام سیستم":"system_name", "نام کاربر":"username", "آدرس IP":"ip_address",
    "آدرس MAC":"mac_address", "آدرس MAC ":"mac_address", "سیستم‌عامل":"operating_system",
    "سیستم عامل":"operating_system", "نسخه سیستم‌عامل":"os_version", "نسخه سیستم عامل":"os_version",
    "سازنده":"manufacturer", "مدل":"model", "پردازنده":"processor", "RAM (GB)":"ram_gb",
    "فضای ذخیره‌سازی (GB)":"storage_gb", "نام آنتی‌ویروس":"antivirus_name",
    "نسخه آنتی‌ویروس":"antivirus_version", "آخرین مشاهده":"last_seen",
    "آخرین به‌روزرسانی":"last_update", "واحد سازمانی":"organizational_unit", "منبع داده":"data_source",
}
def text(v):
    if v is None: return ""
    if hasattr(v, "strftime"):
        try: return v.strftime("%Y-%m-%d %H:%M:%S")
        except Exception: pass
    return str(v).strip()

def import_workbook(file_or_path, replace=False):
    wb = load_workbook(file_or_path, data_only=True, read_only=True)
    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    headers = [text(x) for x in next(rows)]
    mapping = {i: HEADERS.get(h) for i, h in enumerate(headers) if HEADERS.get(h)}
    created = 0
    if replace:
        Asset.objects.all().delete()
    for row in rows:
        raw = {headers[i] or f"ستون {i+1}": text(v) for i, v in enumerate(row) if i < len(headers) and text(v)}
        if not any(raw.values()):
            continue
        data = {field: text(row[i]) if i < len(row) else "" for i, field in mapping.items()}
        # Preserve source values and flag suspiciously incomplete/misaligned rows instead of silently correcting them.
        mac = data.get("mac_address", "")
        antivirus = data.get("antivirus_name", "")
        model = data.get("model", "")
        needs_review = bool(
            (mac and not (len(mac.replace("-", "").replace(":", "").strip()) in (12, 17))) or
            (antivirus and ("xlsx" in antivirus.lower() or "detail" in antivirus.lower())) or
            (model.lower() in ("allow usb", "open usb")) or
            (not data.get("system_name") and not data.get("ip_address"))
        )
        Asset.objects.create(**data, source_values=raw, needs_review=needs_review)
        created += 1
    return created
