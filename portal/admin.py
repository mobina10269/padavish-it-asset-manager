from django.contrib import admin
from .models import Asset
@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ("system_name", "username", "ip_address", "operating_system", "needs_review")
    list_filter = ("operating_system", "organizational_unit", "needs_review")
    search_fields = ("system_name", "username", "ip_address", "processor")


from .models import UserActivity

@admin.register(UserActivity)
class UserActivityAdmin(admin.ModelAdmin):
    list_display = ("username_snapshot", "action", "target", "ip_address", "created_at")
    list_filter = ("action", "created_at")
    search_fields = ("username_snapshot", "description", "target")
    readonly_fields = ("user", "username_snapshot", "action", "description", "target", "ip_address", "created_at")
