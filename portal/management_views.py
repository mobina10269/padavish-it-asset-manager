from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import UserActivity
from .management_forms import StaffUserCreateForm

def is_manager(user):
    return bool(user.is_authenticated and (user.is_superuser or user.groups.filter(name="مدیر سیستم").exists()))

manager_required = user_passes_test(is_manager, login_url="/", redirect_field_name=None)

def log_activity(request, action, description="", target=""):
    ip = request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[0].strip() or request.META.get("REMOTE_ADDR")
    UserActivity.objects.create(
        user=request.user if request.user.is_authenticated else None,
        username_snapshot=request.user.get_username() if request.user.is_authenticated else "ناشناس",
        action=action, description=description, target=target, ip_address=ip or None
    )

@login_required
@manager_required
def system_management(request):
    users = User.objects.filter(is_superuser=False).prefetch_related("groups").order_by("is_active", "username")
    total_users = users.count()
    active_users = users.filter(is_active=True).count()
    recent_logs = UserActivity.objects.select_related("user")[:8]
    return render(request, "portal/system_management.html", {
        "users": users, "total_users": total_users, "active_users": active_users,
        "recent_logs": recent_logs, "role_count": 3,
    })

@login_required
@manager_required
def staff_create(request):
    form = StaffUserCreateForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        log_activity(request, "ایجاد کاربر", f"حساب {form.cleaned_data['role']} ایجاد شد: {user.username}", user.username)
        messages.success(request, "حساب کارشناس با موفقیت ایجاد شد.")
        return redirect("system_management")
    return render(request, "portal/staff_form.html", {"form": form, "heading": "ایجاد کاربر جدید"})

@login_required
@manager_required
@require_POST
def staff_toggle(request, user_id):
    user = get_object_or_404(User, pk=user_id, is_superuser=False)
    if user.pk == request.user.pk:
        messages.error(request, "امکان غیرفعال‌کردن حساب خودتان وجود ندارد.")
    else:
        user.is_active = not user.is_active
        user.save(update_fields=["is_active"])
        state = "فعال" if user.is_active else "غیرفعال"
        log_activity(request, "تغییر وضعیت کاربر", f"حساب {user.username} {state} شد.", user.username)
        messages.success(request, f"حساب کاربر {state} شد.")
    return redirect("system_management")

@login_required
@manager_required
def staff_reset_password(request, user_id):
    user = get_object_or_404(User, pk=user_id, is_superuser=False)
    if request.method == "POST":
        password = request.POST.get("password1", "")
        confirm = request.POST.get("password2", "")
        from django.contrib.auth.password_validation import validate_password
        from django.core.exceptions import ValidationError
        errors = []
        if password != confirm:
            errors.append("تکرار رمز عبور یکسان نیست.")
        try:
            validate_password(password, user)
        except ValidationError as exc:
            errors.extend(exc.messages)
        if errors:
            for error in errors: messages.error(request, error)
        else:
            user.set_password(password)
            user.save(update_fields=["password"])
            log_activity(request, "بازنشانی رمز", f"رمز عبور کاربر {user.username} بازنشانی شد.", user.username)
            messages.success(request, "رمز عبور کاربر بازنشانی شد.")
            return redirect("system_management")
    return render(request, "portal/staff_reset_password.html", {"staff_user": user})

@login_required
def manager_change_password(request):
    form = PasswordChangeForm(user=request.user, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        update_session_auth_hash(request, request.user)
        log_activity(request, "تغییر رمز عبور", "کاربر رمز عبور حساب خودش را تغییر داد.")
        messages.success(request, "رمز عبور با موفقیت تغییر کرد.")
        return redirect("system_management" if is_manager(request.user) else "dashboard")
    return render(request, "portal/change_password.html", {"form": form})

@login_required
@manager_required
def activity_log(request):
    qs = UserActivity.objects.select_related("user")
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(Q(username_snapshot__icontains=q) | Q(action__icontains=q) | Q(description__icontains=q) | Q(target__icontains=q))
    page = Paginator(qs, 30).get_page(request.GET.get("page"))
    return render(request, "portal/activity_log.html", {"page": page, "q": q})
