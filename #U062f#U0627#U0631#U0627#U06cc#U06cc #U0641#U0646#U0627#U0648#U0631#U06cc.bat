
@echo off
title سامانه مدیریت فناوری اطلاعات
cd /d C:\padvish_it_portal

start "" http://127.0.0.1:7000/

venv\Scripts\python.exe manage.py runserver 127.0.0.1:7000

pause
