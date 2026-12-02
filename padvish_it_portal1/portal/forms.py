from django import forms
from .models import Asset


class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        # همه فیلدهای عملیاتی دارایی برای ثبت و ویرایش در دسترس‌اند؛
        # فیلدهای فنیِ داخلی/خامِ واردسازی در فرم نمایش داده نمی‌شوند.
        fields = (
            "first_name", "last_name", "personnel_code", "national_id",
            "system_name", "username", "ip_address",
            "operating_system", "os_version", "model", "processor",
            "ram_gb", "storage_gb", "antivirus_name", "antivirus_version",
            "last_update",
        )
        widgets = {name: forms.TextInput(attrs={"class": "field-input"}) for name in fields}
