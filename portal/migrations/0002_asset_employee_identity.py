from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("portal", "0001_initial")]

    operations = [
        migrations.AddField(model_name="asset", name="first_name", field=models.CharField(blank=True, db_index=True, max_length=150, verbose_name="نام")),
        migrations.AddField(model_name="asset", name="last_name", field=models.CharField(blank=True, db_index=True, max_length=150, verbose_name="نام خانوادگی")),
        migrations.AddField(model_name="asset", name="personnel_code", field=models.CharField(blank=True, db_index=True, max_length=50, verbose_name="کد پرسنلی")),
        migrations.AddField(model_name="asset", name="national_id", field=models.CharField(blank=True, db_index=True, max_length=20, verbose_name="کد ملی")),
    ]
