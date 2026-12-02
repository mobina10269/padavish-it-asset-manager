from django.db import models

class StaffMember(models.Model):
    POSITION_CHOICES = [
        ("manager", "مدیر فناوری اطلاعات"),
        ("network", "کارشناس شبکه"),
        ("software", "کارشناس نرم‌افزار و سامانه‌ها"),
        ("security", "کارشناس امنیت و حفاظت از داده‌ها"),
    ]

    full_name = models.CharField("نام و نام خانوادگی", max_length=150)
    personnel_code = models.CharField("کد پرسنلی", max_length=30, blank=True)
    position = models.CharField("سمت سازمانی", max_length=20, choices=POSITION_CHOICES)
    phone = models.CharField("شماره تماس", max_length=30, blank=True)
    email = models.EmailField("ایمیل", blank=True)
    description = models.TextField("شرح وظایف / توضیحات", blank=True)
    is_active = models.BooleanField("فعال", default=True)
    created_at = models.DateTimeField("تاریخ ثبت", auto_now_add=True)

    class Meta:
        verbose_name = "کارمند مرکز فناوری اطلاعات"
        verbose_name_plural = "کارکنان مرکز فناوری اطلاعات"
        ordering = ["position", "full_name"]

    def __str__(self):
        return f"{self.full_name} - {self.get_position_display()}"
