# Merge the two parallel portal migration branches safely.
from django.db import migrations

class Migration(migrations.Migration):
    dependencies = [
        ("portal", "0003_normalize_operating_system"),
        ("portal", "0003_system_management"),
    ]
    operations = []
