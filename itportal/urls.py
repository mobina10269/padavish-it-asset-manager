from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.urls import path
from portal import views
from portal.login_views import CaptchaLoginView
from portal import management_views as management

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", CaptchaLoginView.as_view(), name="login"),
    path("", login_required(views.dashboard), name="dashboard"),
    path("logout/", views.logout_view, name="logout"),
    path("assets/", login_required(views.asset_list), name="asset_list"),
    path("status/<str:status>/", login_required(views.status_assets), name="status_assets"),
    path("assets/new/", login_required(views.asset_create), name="asset_create"),
    path("assets/<int:pk>/", login_required(views.asset_detail), name="asset_detail"),
    path("assets/<int:pk>/qr/", login_required(views.asset_qr), name="asset_qr"),
    path("assets/<int:pk>/edit/", login_required(views.asset_update), name="asset_update"),
    path("assets/<int:pk>/delete/", login_required(views.asset_delete), name="asset_delete"),
    path("transfer/", login_required(views.data_transfer), name="data_transfer"),
    path("import/", login_required(views.import_excel), name="import_excel"),
    path("export/", login_required(views.export_excel), name="export_excel"),
    path("system/", management.system_management, name="system_management"),
    path("system/users/new/", management.staff_create, name="staff_create"),
    path("system/users/<int:user_id>/toggle/", management.staff_toggle, name="staff_toggle"),
    path("system/users/<int:user_id>/reset-password/", management.staff_reset_password, name="staff_reset_password"),
    path("system/change-password/", management.manager_change_password, name="manager_change_password"),
    path("system/activity/", management.activity_log, name="activity_log"),
]
