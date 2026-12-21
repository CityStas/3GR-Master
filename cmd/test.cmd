@echo off
setlocal
rem --- this launcher lives in cmd\; the repo root is one level up ---
rem --- shared paths (GS_ROOT, GS_PROJECTS, PY, NO_PROXY) come from one place ----
call "%~dp0_env.cmd"
set "PY=%GS_ROOT%.venv\Scripts\python.exe"
if not exist "%PY%" ( echo [ERROR] Python venv not found: "%PY%" & exit /b 1 )
cd /d "%GS_ROOT%"

rem --- every tests\test_*.py; a new test file is picked up without editing this list ---
set "RC=0"
for %%F in (tests\test_*.py) do (
  echo.
  echo === %%F ===
  "%PY%" "%%F" %*
  if errorlevel 1 set "RC=1"
)

echo.
if "%RC%"=="0" (echo ALL TEST FILES PASSED) else (echo SOME TESTS FAILED)
exit /b %RC%
