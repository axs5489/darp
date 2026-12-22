@echo off
setlocal EnableDelayedExpansion

set "BEFORE=%TEMP%\arp_before.txt"
set "AFTER=%TEMP%\arp_after.txt"

echo ==================================================
echo ================ Initial ARP Scan ================
echo ==================================================
arp -a > "%BEFORE%"
type "%BEFORE%"

echo.
echo Plug in your device. Then, Press Enter to run ARP again.
set /p "dummy="

echo ==================================================
echo ================ Second ARP Scan =================
echo ==================================================
arp -a > "%AFTER%"
type "%AFTER%"

echo ==================================================
echo =============== Found New Devices ================
echo ==================================================
set "FOUND=0"

for /f "tokens=1,2,3" %%A in ('type "%AFTER%" ^| findstr /R /C:"^[]*[0-9][0-9]*\."') do (
  set "IP=%%A"
	set "MAC=%%B"
	echo 1
  findstr /L /C:"!IP! " "%BEFORE%" >nul

  if errorlevel 1 (
    echo IP: !IP!   MAC: !MAC!
    set "FOUND=1"
  )
)

if "!FOUND!"=="0" (
  echo No new devices found
)

del "%BEFORE%"
del "%AFTER%"

echo.
pause
endlocal