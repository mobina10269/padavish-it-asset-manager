from io import BytesIO
from django.contrib import messages
from django.contrib.auth import logout as auth_logout
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from openpyxl import Workbook, load_workbook
from .models import Asset
from .forms import AssetForm, AssetCreateForm, AssetEditForm
from .importer import import_workbook
from .os_utils import normalize_os_name

def dashboard(request):
    assets = Asset.objects.all()
    os_stats = assets.exclude(operating_system="").values("operating_system").annotate(total=Count("id")).order_by("-total")
    all_assets = list(assets.only(
        "needs_review", "first_name", "last_name", "personnel_code", "national_id", "ip_address", "last_update"
    ))
    review_count = sum(1 for item in all_assets if item.requires_review)
    warning_count = sum(1 for item in all_assets if item.is_stale)
    normal_count = sum(1 for item in all_assets if not item.requires_review and not item.is_stale)
    return render(request, "portal/dashboard.html", {
        "total": assets.count(),
        "ip_count": assets.exclude(ip_address="").values("ip_address").distinct().count(),
        "user_count": assets.exclude(username="").values("username").distinct().count(),
        "review_count": review_count,
        "normal_count": normal_count,
        "warning_count": warning_count,
        "recent": assets.order_by("-updated_at")[:8],
        "os_stats": os_stats,
    })

def asset_list(request):
    qs = Asset.objects.all()
    q = request.GET.get("q", "").strip()
    os_name = normalize_os_name(request.GET.get("os", "").strip())
    review = request.GET.get("review", "").strip()
    if q:
        qs = qs.filter(Q(first_name__icontains=q)|Q(last_name__icontains=q)|Q(personnel_code__icontains=q)|Q(national_id__icontains=q)|Q(system_name__icontains=q)|Q(username__icontains=q)|Q(ip_address__icontains=q)|Q(operating_system__icontains=q)|Q(processor__icontains=q))
    if os_name:
        qs = qs.filter(operating_system=os_name)
    if review in ("1", "0", "warning"):
        candidates = list(qs)
        if review == "1":
            qs = [asset for asset in candidates if asset.requires_review]
        else:
            if review == "warning":
                qs = [asset for asset in candidates if asset.is_stale]
            else:
                qs = [asset for asset in candidates if not asset.requires_review and not asset.is_stale]
    page = Paginator(qs, 20).get_page(request.GET.get("page"))
    os_options = Asset.objects.exclude(operating_system="").values_list("operating_system", flat=True).distinct().order_by("operating_system")
    return render(request, "portal/asset_list.html", {"page":page,"q":q,"os_options":os_options,"os_selected":os_name,"review":review})

def asset_detail(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    return render(request, "portal/asset_detail.html", {"asset":asset})

def asset_create(request):
    form = AssetCreateForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save()
        messages.success(request, "دارایی جدید ثبت شد.")
        return redirect("asset_detail", pk=obj.pk)
    return render(request, "portal/asset_form.html", {"form":form,"heading":"ثبت دارایی"})

def asset_update(request, pk):
    obj = get_object_or_404(Asset, pk=pk)
    form = AssetEditForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تغییرات ذخیره شد.")
        return redirect("asset_detail", pk=obj.pk)
    return render(request, "portal/asset_form.html", {"form":form,"heading":"ویرایش دارایی"})

def asset_delete(request, pk):
    obj = get_object_or_404(Asset, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "دارایی حذف شد.")
        return redirect("asset_list")
    return render(request, "portal/confirm_delete.html", {"asset":obj})

def data_transfer(request):
    return render(request, "portal/data_transfer.html")


def import_excel(request):
    if request.method == "POST" and request.FILES.get("file"):
        f = request.FILES["file"]
        if not f.name.lower().endswith((".xlsx", ".xlsm")):
            messages.error(request, "فقط فایل Excel با پسوند xlsx قابل قبول است.")
        else:
            replace = request.POST.get("replace") == "yes"
            try:
                count = import_workbook(f, replace=replace)
                messages.success(request, f"{count} ردیف با موفقیت وارد شد.")
                return redirect("asset_list")
            except Exception as exc:
                messages.error(request, f"ورود فایل انجام نشد: {exc}")
    return render(request, "portal/import.html")

def export_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "دارایی‌ها"
    headers = ["نام","نام خانوادگی","کد پرسنلی","کد ملی","نام سیستم","نام کاربر","آدرس IP","آدرس MAC خام","سیستم‌عامل","نسخه سیستم‌عامل","سازنده","مدل","پردازنده","RAM (GB)","فضای ذخیره‌سازی (GB)","نام آنتی‌ویروس","نسخه آنتی‌ویروس","آخرین مشاهده","آخرین به‌روزرسانی","واحد سازمانی","منبع داده","نیازمند بررسی"]
    ws.append(headers)
    fields = ["first_name","last_name","personnel_code","national_id","system_name","username","ip_address","mac_address","operating_system","os_version","manufacturer","model","processor","ram_gb","storage_gb","antivirus_name","antivirus_version","last_seen","last_update","organizational_unit","data_source","needs_review"]
    for a in Asset.objects.all():
        ws.append([getattr(a,f) for f in fields])
    for col in ws.columns:
        letter = col[0].column_letter
        ws.column_dimensions[letter].width = min(max(max(len(str(c.value or "")) for c in col)+2, 14), 36)
    out = BytesIO()
    wb.save(out)
    response = HttpResponse(out.getvalue(), content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename="padvish-assets.xlsx"'
    return response


@require_POST
def logout_view(request):
    auth_logout(request)
    return redirect("admin:login")
