from django import forms
from django.contrib.auth.models import User, Group
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

class StaffUserCreateForm(forms.Form):
    first_name = forms.CharField(label="نام", max_length=150, widget=forms.TextInput(attrs={"class":"field-input"}))
    last_name = forms.CharField(label="نام خانوادگی", max_length=150, widget=forms.TextInput(attrs={"class":"field-input"}))
    username = forms.CharField(label="نام کاربری", max_length=150, widget=forms.TextInput(attrs={"class":"field-input","dir":"ltr"}))
    password1 = forms.CharField(label="رمز عبور", widget=forms.PasswordInput(attrs={"class":"field-input","autocomplete":"new-password"}))
    password2 = forms.CharField(label="تکرار رمز عبور", widget=forms.PasswordInput(attrs={"class":"field-input","autocomplete":"new-password"}))
    role = forms.ChoiceField(label="نقش کاربر", choices=(("کارشناس IT", "کارشناس IT"), ("کارشناس حراست", "کارشناس حراست")), widget=forms.Select(attrs={"class":"field-input"}))

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("این نام کاربری قبلاً ثبت شده است.")
        return username

    def clean(self):
        data = super().clean()
        p1, p2 = data.get("password1"), data.get("password2")
        if p1 and p2 and p1 != p2:
            self.add_error("password2", "تکرار رمز عبور با رمز اصلی یکسان نیست.")
        if p1:
            try:
                validate_password(p1)
            except ValidationError as exc:
                self.add_error("password1", exc)
        return data

    def save(self):
        user = User(
            username=self.cleaned_data["username"],
            first_name=self.cleaned_data["first_name"],
            last_name=self.cleaned_data["last_name"],
            is_active=True,
            is_staff=False,
            is_superuser=False,
        )
        user.set_password(self.cleaned_data["password1"])
        user.save()
        group, _ = Group.objects.get_or_create(name=self.cleaned_data["role"])
        user.groups.set([group])
        return user
