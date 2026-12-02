# Resolve the two parallel 0003 migrations without changing their operations.
from django.db import migrations

class Migration(migrations.Migration):
    dependencies = [
        ("portal", "0003_normalize_operating_system"),
        ("portal", "0003_system_management"),
    ]
    operations = []
