from django.contrib import admin
from .models import Asset
@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ("system_name", "username", "ip_address", "operating_system", "needs_review")
    list_filter = ("operating_system", "organizational_unit", "needs_review")
    search_fields = ("system_name", "username", "ip_address", "processor")
