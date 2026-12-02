@echo off
title اجازه دسترسي شبکه محلي به سامانه
netsh advfirewall firewall add rule name="Padavish IT Portal TCP 7000" dir=in action=allow protocol=TCP localport=7000 profile=private
echo.
echo Firewall rule added for Private networks, TCP port 7000.
echo If access still fails, check that Windows network profile is Private.
pause
