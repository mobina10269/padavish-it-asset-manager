def system_permissions(request):
    user = getattr(request, "user", None)
    authenticated = bool(user and user.is_authenticated)
    groups = user.groups.values_list("name", flat=True) if authenticated else []
    group_names = set(groups)
    can_manage = bool(authenticated and (user.is_superuser or "مدیر سیستم" in group_names))
    can_manage_assets = bool(authenticated and (user.is_superuser or group_names.intersection({"مدیر سیستم", "کارشناس IT"})))
    return {"can_manage_system": can_manage, "can_manage_assets": can_manage_assets}
