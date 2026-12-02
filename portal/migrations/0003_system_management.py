# Generated for the system-management feature.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

def create_default_groups(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.get_or_create(name="مدیر سیستم")
    Group.objects.get_or_create(name="کارشناس IT")

class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
        ("portal", "0002_asset_employee_identity"),
    ]
    operations = [
        migrations.CreateModel(
            name="UserActivity",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("username_snapshot", models.CharField(max_length=150, verbose_name="نام کاربری")),
                ("action", models.CharField(max_length=80, verbose_name="نوع فعالیت")),
                ("description", models.CharField(blank=True, max_length=500, verbose_name="شرح فعالیت")),
                ("target", models.CharField(blank=True, max_length=255, verbose_name="موضوع")),
                ("ip_address", models.GenericIPAddressField(blank=True, null=True, verbose_name="آدرس IP")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="زمان فعالیت")),
                ("user", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="portal_activities", to=settings.AUTH_USER_MODEL)),
            ],
            options={"verbose_name": "گزارش فعالیت", "verbose_name_plural": "گزارش فعالیت‌ها", "ordering": ["-created_at"]},
        ),
        migrations.RunPython(create_default_groups, migrations.RunPython.noop),
    ]
