from django.core.management.base import BaseCommand
from pathlib import Path
from portal.importer import import_workbook
class Command(BaseCommand):
    help = "Import asset records from an Excel workbook"
    def add_arguments(self, parser):
        parser.add_argument("file", nargs="?", default="data/پادویش.xlsx")
        parser.add_argument("--replace", action="store_true")
    def handle(self, *args, **opts):
        path = Path(opts["file"])
        if not path.exists():
            raise SystemExit(f"Excel file not found: {path}")
        count = import_workbook(path, replace=opts["replace"])
        self.stdout.write(self.style.SUCCESS(f"{count} records imported"))
