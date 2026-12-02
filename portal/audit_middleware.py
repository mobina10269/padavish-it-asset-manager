class PortalActivityMiddleware:
    """Record successful authentication and data-changing portal actions."""
    TRACKED_POSTS = {
        "asset_create": ("ثبت دارایی", "دارایی جدید ثبت شد"),
        "asset_update": ("ویرایش دارایی", "اطلاعات دارایی ویرایش شد"),
        "asset_delete": ("حذف دارایی", "دارایی حذف شد"),
        "import_excel": ("ورود گروهی اطلاعات", "فایل اطلاعات دارایی‌ها وارد شد"),
        "export_excel": ("خروجی اطلاعات", "فایل خروجی دارایی‌ها دریافت شد"),
    }

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        user = getattr(request, "user", None)
        if not user or not user.is_authenticated or response.status_code >= 400:
            return response
        route = getattr(getattr(request, "resolver_match", None), "url_name", None)
        action = description = None
        if route == "login" and request.method == "POST":
            action, description = "ورود به سامانه", "ورود کاربر با موفقیت انجام شد"
        elif request.method == "POST" and route in self.TRACKED_POSTS:
            action, description = self.TRACKED_POSTS[route]
        elif route == "export_excel" and request.method == "GET":
            action, description = "خروجی اطلاعات", "فایل خروجی دارایی‌ها دریافت شد"
        if action:
            from .models import UserActivity
            ip = request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[0].strip() or request.META.get("REMOTE_ADDR")
            UserActivity.objects.create(
                user=user, username_snapshot=user.get_username(),
                action=action, description=description,
                target=request.path[:255], ip_address=ip or None
            )
        return response
