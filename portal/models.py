from django.db import models
from datetime import date, datetime
import re
from .os_utils import normalize_os_name

class Asset(models.Model):
    first_name = models.CharField("نام", max_length=150, blank=True, db_index=True)
    last_name = models.CharField("نام خانوادگی", max_length=150, blank=True, db_index=True)
    personnel_code = models.CharField("کد پرسنلی", max_length=50, blank=True, db_index=True)
    national_id = models.CharField("کد ملی", max_length=20, blank=True, db_index=True)
    system_name = models.CharField("نام سیستم", max_length=255, blank=True, db_index=True)
    username = models.CharField("نام کاربر", max_length=255, blank=True, db_index=True)
    ip_address = models.CharField("آدرس IP", max_length=100, blank=True, db_index=True)
    mac_address = models.CharField("آدرس MAC (خام اکسل)", max_length=255, blank=True)
    operating_system = models.CharField("سیستم‌عامل", max_length=255, blank=True, db_index=True)
    os_version = models.CharField("نسخه سیستم‌عامل", max_length=255, blank=True)
    manufacturer = models.CharField("سازنده", max_length=255, blank=True)
    model = models.CharField("مدل", max_length=255, blank=True)
    processor = models.CharField("پردازنده", max_length=500, blank=True)
    ram_gb = models.CharField("RAM (GB)", max_length=100, blank=True)
    storage_gb = models.CharField("فضای ذخیره‌سازی (GB)", max_length=100, blank=True)
    antivirus_name = models.CharField("نام آنتی‌ویروس", max_length=255, blank=True)
    antivirus_version = models.CharField("نسخه آنتی‌ویروس", max_length=255, blank=True)
    last_seen = models.CharField("آخرین مشاهده", max_length=255, blank=True)
    last_update = models.CharField("آخرین به‌روزرسانی", max_length=255, blank=True)
    organizational_unit = models.CharField("واحد سازمانی", max_length=255, blank=True, db_index=True)
    data_source = models.CharField("منبع داده", max_length=255, blank=True)
    source_values = models.JSONField(default=dict, blank=True)
    needs_review = models.BooleanField("نیازمند بررسی داده", default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["system_name", "id"]
        verbose_name = "دارایی"
        verbose_name_plural = "دارایی‌ها"

    def save(self, *args, **kwargs):
        original = str(self.operating_system or "")
        normalized = normalize_os_name(original)
        if normalized != original:
            self.operating_system = normalized
            if kwargs.get("update_fields") is not None:
                kwargs["update_fields"] = set(kwargs["update_fields"]) | {"operating_system"}
        return super().save(*args, **kwargs)

    @property
    def requires_review(self):
        """Flag an asset when any required identity field is blank."""
        required_values = (
            self.first_name,
            self.last_name,
            self.personnel_code,
            self.national_id,
            self.ip_address,
        )
        # The dashboard's "needs review" status is based only on the five
        # identity fields explicitly required by the organization.
        return any(not str(value or "").strip() for value in required_values)

    @property
    def is_stale(self):
        """True when the last update is more than 30 days old.

        Accepts ISO/Gregorian dates and common Jalali date strings.
        Missing or unrecognised dates are treated as warning because freshness
        cannot be verified.
        """
        raw = str(self.last_update or "").strip()
        if not raw:
            return True

        digits = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
        raw = raw.translate(digits).replace("\u200f", "").replace("\u200e", "").strip()

        def jalali_to_gregorian(jy, jm, jd):
            jy += 1595
            days = -355668 + (365 * jy) + ((jy // 33) * 8) + (((jy % 33) + 3) // 4) + jd
            if jm < 7:
                days += (jm - 1) * 31
            else:
                days += 186 + ((jm - 7) * 30)
            gy = 400 * (days // 146097)
            days %= 146097
            if days > 36524:
                gy += 100 * ((days - 1) // 36524)
                days = (days - 1) % 36524
                if days >= 365:
                    days += 1
            gy += 4 * (days // 1461)
            days %= 1461
            if days > 365:
                gy += (days - 1) // 365
                days = (days - 1) % 365
            gd = days + 1
            leap = (gy % 4 == 0 and gy % 100 != 0) or (gy % 400 == 0)
            month_days = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            gm = 1
            while gm <= 12 and gd > month_days[gm - 1]:
                gd -= month_days[gm - 1]
                gm += 1
            return date(gy, gm, gd)

        parsed = None
        # ISO datetime strings are common in Excel imports.
        try:
            parsed = datetime.fromisoformat(raw.replace("Z", "+00:00")).date()
        except (ValueError, TypeError):
            pass

        if parsed is None:
            match = re.search(r"(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", raw)
            if match:
                y, m, d = map(int, match.groups())
                try:
                    parsed = jalali_to_gregorian(y, m, d) if 1300 <= y <= 1500 else date(y, m, d)
                except ValueError:
                    parsed = None

        if parsed is None:
            match = re.search(r"(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})", raw)
            if match:
                d, m, y = map(int, match.groups())
                try:
                    parsed = jalali_to_gregorian(y, m, d) if 1300 <= y <= 1500 else date(y, m, d)
                except ValueError:
                    parsed = None

        # A record without a readable update date cannot be marked suitable:
        # it is grouped under the warning status until its date is corrected.
        return parsed is None or (date.today() - parsed).days > 30

    def __str__(self):
        return self.system_name or f"دارایی #{self.pk}"


class UserActivity(models.Model):
    user = models.ForeignKey("auth.User", on_delete=models.SET_NULL, null=True, blank=True, related_name="portal_activities")
    username_snapshot = models.CharField("نام کاربری", max_length=150)
    action = models.CharField("نوع فعالیت", max_length=80)
    description = models.CharField("شرح فعالیت", max_length=500, blank=True)
    target = models.CharField("موضوع", max_length=255, blank=True)
    ip_address = models.GenericIPAddressField("آدرس IP", null=True, blank=True)
    created_at = models.DateTimeField("زمان فعالیت", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "گزارش فعالیت"
        verbose_name_plural = "گزارش فعالیت‌ها"

    def __str__(self):
        return f"{self.username_snapshot} - {self.action}"
