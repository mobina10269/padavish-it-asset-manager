from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Asset", fields=[
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
        ("system_name", models.CharField(blank=True, db_index=True, max_length=255, verbose_name="نام سیستم")),
        ("username", models.CharField(blank=True, db_index=True, max_length=255, verbose_name="نام کاربر")),
        ("ip_address", models.CharField(blank=True, db_index=True, max_length=100, verbose_name="آدرس IP")),
        ("mac_address", models.CharField(blank=True, max_length=255, verbose_name="آدرس MAC (خام اکسل)")),
        ("operating_system", models.CharField(blank=True, db_index=True, max_length=255, verbose_name="سیستم‌عامل")),
        ("os_version", models.CharField(blank=True, max_length=255, verbose_name="نسخه سیستم‌عامل")),
        ("manufacturer", models.CharField(blank=True, max_length=255, verbose_name="سازنده")),
        ("model", models.CharField(blank=True, max_length=255, verbose_name="مدل")),
        ("processor", models.CharField(blank=True, max_length=500, verbose_name="پردازنده")),
        ("ram_gb", models.CharField(blank=True, max_length=100, verbose_name="RAM (GB)")),
        ("storage_gb", models.CharField(blank=True, max_length=100, verbose_name="فضای ذخیره‌سازی (GB)")),
        ("antivirus_name", models.CharField(blank=True, max_length=255, verbose_name="نام آنتی‌ویروس")),
        ("antivirus_version", models.CharField(blank=True, max_length=255, verbose_name="نسخه آنتی‌ویروس")),
        ("last_seen", models.CharField(blank=True, max_length=255, verbose_name="آخرین مشاهده")),
        ("last_update", models.CharField(blank=True, max_length=255, verbose_name="آخرین به‌روزرسانی")),
        ("organizational_unit", models.CharField(blank=True, db_index=True, max_length=255, verbose_name="واحد سازمانی")),
        ("data_source", models.CharField(blank=True, max_length=255, verbose_name="منبع داده")),
        ("source_values", models.JSONField(blank=True, default=dict)),
        ("needs_review", models.BooleanField(db_index=True, default=False, verbose_name="نیازمند بررسی داده")),
        ("created_at", models.DateTimeField(auto_now_add=True)),
        ("updated_at", models.DateTimeField(auto_now=True)),
    ], options={"verbose_name":"دارایی","verbose_name_plural":"دارایی‌ها","ordering":["system_name","id"]})]
