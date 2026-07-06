@echo off
title Deploy to Render
cd /d "%~dp0"

echo.
echo  ============================================
echo   DEPLOY SPEED-SHIPPING TO RENDER
echo  ============================================
echo.

git status -sb
echo.

echo  Step 1: Push latest code to GitHub...
git push origin main
if errorlevel 1 (
    echo.
    echo  Git push failed. Fix auth or network, then run this again.
    pause
    exit /b 1
)

echo.
echo  Step 2: Open Render dashboard...
start "" "https://dashboard.render.com/"

echo.
echo  If the service is NOT created yet:
echo    1. Sign in with GitHub
echo    2. New + ^> Blueprint
echo    3. Select Rendolf-22480966/Speed-Shipping-Company
echo    4. Set RBH_ADMIN_PASS to your officer password
echo    5. Click Apply and wait for Live
echo.
echo  If the service already exists:
echo    1. Open speed-shipping-security
echo    2. Click Manual Deploy ^> Deploy latest commit
echo.
echo  Live URL (after deploy):
echo    https://speed-shipping-security.onrender.com/
echo.
pause
