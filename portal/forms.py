from django import forms
from .models import Asset


class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = [
            "first_name",
            "last_name",
            "personnel_code",
            "national_id",
            "system_name",
            "username",
            "ip_address",
            "operating_system",
            "os_version",
            "model",
            "processor",
            "ram_gb",
            "storage_gb",
            "antivirus_name",
            "antivirus_version",
            "last_update",
        ]
        widgets = {
            name: forms.TextInput(attrs={"class": "field-input"})
            for name in fields
        }


class AssetCreateForm(AssetForm):
    class Meta(AssetForm.Meta):
        fields = list(AssetForm.Meta.fields)


class AssetEditForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = [
            "first_name",
            "last_name",
            "personnel_code",
            "national_id",
            "system_name",
            "username",
            "ip_address",
            "operating_system",
            "os_version",
            "manufacturer",
            "model",
            "processor",
            "ram_gb",
            "storage_gb",
            "antivirus_name",
            "antivirus_version",
            "last_update",
        ]
        labels = {
            "first_name": "نام",
            "last_name": "نام خانوادگی",
            "personnel_code": "کد پرسنلی",
            "national_id": "کد ملی",
            "system_name": "نام سیستم",
            "username": "نام کاربر",
            "ip_address": "آدرس IP",
            "operating_system": "سیستم عامل",
            "os_version": "نسخه سیستم عامل",
            "manufacturer": "سازنده",
            "model": "مدل",
            "processor": "پردازنده",
            "ram_gb": "RAM (GB)",
            "storage_gb": "فضای ذخیره‌سازی (GB)",
            "antivirus_name": "نام آنتی‌ویروس",
            "antivirus_version": "نسخه آنتی‌ویروس",
            "last_update": "آخرین به‌روزرسانی",
        }
        widgets = {
            name: forms.TextInput(attrs={"class": "field-input"})
            for name in fields
        }
