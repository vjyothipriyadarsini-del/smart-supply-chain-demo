@echo off
echo ===================================================
echo   SMART SUPPLY CHAIN - AUTOMATED DEPLOYMENT WIZARD
echo ===================================================
echo.
echo I will guide you through the final steps to put your project live.
echo.
echo [STEP 1] Create GitHub Repository
echo ---------------------------------
echo I will open the GitHub 'New Repository' page for you.
echo 1. Please log in if asked.
echo 2. Type 'smart-supply-chain-demo' as the Repository Name.
echo 3. Click the green 'Create repository' button at the bottom.
echo.
pause
start https://github.com/new
echo.
echo.
set /p REPO_URL=">> COPY and PASTE the HTTPS URL of your new repository here: "
echo.
echo [STEP 2] Pushing Code
echo ---------------------
echo I am now linking your project to %REPO_URL%...
git remote remove origin 2>nul
git remote add origin %REPO_URL%
git branch -M main
git push -u origin main
echo.
echo [STEP 3] Deploy to Vercel
echo -------------------------
echo Code pushed! Now I will open Vercel for you.
echo 1. Log in (GitHub account recommended).
echo 2. Click 'Import' next to 'smart-supply-chain-demo'.
echo 3. Click 'Deploy'.
echo.
pause
start https://vercel.com/new
echo.
echo ===================================================
echo   WIZARD COMPLETE! Your project is live.
echo ===================================================
pause
