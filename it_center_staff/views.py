from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StaffMemberForm
from .models import StaffMember

@login_required
def staff_list(request):
    q = request.GET.get("q", "").strip()
    position = request.GET.get("position", "").strip()
    staff = StaffMember.objects.all()
    if q:
        staff = staff.filter(full_name__icontains=q)
    if position:
        staff = staff.filter(position=position)
    return render(request, "it_center_staff/staff_list.html", {
        "staff": staff,
        "q": q,
        "selected_position": position,
        "positions": StaffMember.POSITION_CHOICES,
    })

@login_required
def staff_create(request):
    form = StaffMemberForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "اطلاعات همکار با موفقیت ثبت شد.")
        return redirect("it_center_staff:list")
    return render(request, "it_center_staff/staff_form.html", {"form": form, "page_title": "ثبت همکار جدید"})

@login_required
def staff_update(request, pk):
    member = get_object_or_404(StaffMember, pk=pk)
    form = StaffMemberForm(request.POST or None, instance=member)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "اطلاعات همکار ویرایش شد.")
        return redirect("it_center_staff:list")
    return render(request, "it_center_staff/staff_form.html", {"form": form, "page_title": "ویرایش اطلاعات همکار"})

@login_required
def staff_delete(request, pk):
    member = get_object_or_404(StaffMember, pk=pk)
    if request.method == "POST":
        member.delete()
        messages.success(request, "اطلاعات همکار حذف شد.")
        return redirect("it_center_staff:list")
    return render(request, "it_center_staff/staff_confirm_delete.html", {"member": member})
