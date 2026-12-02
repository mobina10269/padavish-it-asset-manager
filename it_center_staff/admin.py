from django.contrib import admin
from .models import StaffMember

@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ("full_name", "position", "personnel_code", "phone", "is_active")
    list_filter = ("position", "is_active")
    search_fields = ("full_name", "personnel_code", "phone", "email")
    list_editable = ("is_active",)
    ordering = ("position", "full_name")
