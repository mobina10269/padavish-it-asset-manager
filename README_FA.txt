ماژول مدیریت کارکنان مرکز فناوری اطلاعات - Django

این بسته برای پروژه Django قبلی شما آماده شده است. این یک اپلیکیشن مستقل است و اطلاعات را در پایگاه داده اصلی پروژه ذخیره می‌کند.

سمت‌های تعریف‌شده:
1) رئیس فناوری اطلاعات
2) کارشناس مسئول فناوری اطلاعات
3) کارشناس فناوری اطلاعات
4) کارشناس هوشمندسازی 

روش نصب:
1- پوشه it_center_staff را کنار پوشه‌های برنامه‌های Django پروژه خود کپی کنید.
2- در فایل settings.py، نام it_center_staff را به INSTALLED_APPS اضافه کنید:
   INSTALLED_APPS = [..., "it_center_staff"]
3- در فایل urls.py اصلی پروژه، این مسیرها را اضافه کنید:
   from django.urls import path, include
   urlpatterns = [
       ...,
       path("it-staff/", include("it_center_staff.urls")),
   ]
4- در CMD و پوشه‌ای که manage.py قرار دارد اجرا کنید:
   python manage.py makemigrations it_center_staff
   python manage.py migrate
5- سرور را اجرا کنید (برای پورت 7000):
   python manage.py runserver 0.0.0.0:7000

نشانی صفحه:
http://localhost:7000/it-staff/

نکته:
- برای مشاهده و ثبت اطلاعات باید کاربر وارد سامانه شده باشد.
- برای ساخت کاربر مدیر در صورت نداشتن حساب مدیر:
  python manage.py createsuperuser
- پنل مدیریت Django نیز از مسیر /admin/ در دسترس است.
- نام ماژول: it_center_staff

این بسته، ماژول کارکنان و سمت‌ها است و جایگزین کل سامانه فناوری اطلاعات نیست.
