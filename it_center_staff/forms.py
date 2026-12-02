from django import forms
from .models import StaffMember

class StaffMemberForm(forms.ModelForm):
    class Meta:
        model = StaffMember
        fields = [
            "full_name", "personnel_code", "position", "phone",
            "email", "description", "is_active"
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }
