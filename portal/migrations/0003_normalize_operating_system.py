from django.db import migrations
from portal.os_utils import normalize_os_name


def normalize_existing_os(apps, schema_editor):
    Asset = apps.get_model("portal", "Asset")
    for asset in Asset.objects.only("id", "operating_system").iterator():
        normalized = normalize_os_name(asset.operating_system)
        if normalized != asset.operating_system:
            Asset.objects.filter(pk=asset.pk).update(operating_system=normalized)


class Migration(migrations.Migration):
    dependencies = [("portal", "0002_asset_employee_identity")
    ]
    operations = [migrations.RunPython(normalize_existing_os, migrations.RunPython.noop)]
