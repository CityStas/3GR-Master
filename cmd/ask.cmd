@echo off
setlocal
rem --- shared paths (GS_ROOT, GS_PROJECTS, PY, NO_PROXY) come from one place ----
call "%~dp0_env.cmd"

set "PY=%GS_ROOT%.venv\Scripts\python.exe"
if not exist "%PY%" (
  echo [ERROR] Python venv not found: "%PY%"
  exit /b 1
)

set "PI_CODING_AGENT_DIR=%GS_ROOT%pi-home-three"
set "PI_SKIP_VERSION_CHECK=1"
set "PI_TELEMETRY=0"

if "%~1"=="" (
  echo Usage: ask.cmd "your task for the active engine's agent"
  echo        The project is taken from data\active_project.txt
  echo        ^(set it once with: agent.cmd projects\^<engine^>\^<name^>^)
  exit /b 2
)

rem --- Engine profile from the active project, same resolver as pi-here/agent ---
set "GS_PROJECT="
set "GS_ENGINE="
set "GS_PROFILE="
for /f "usebackq delims=" %%L in (`%PY% "%GS_ROOT%tools\project_context.py" --shell`) do call %%L
if defined GS_PROFILE set "PI_CODING_AGENT_DIR=%GS_PROFILE%"
set "PROJ=%GS_PROJECT%"

cd /d "%GS_ROOT%"
if not "%PROJ%"=="" (
  echo Active project: %PROJ%  ^(engine: %GS_ENGINE%^)
  set "THREE_PROJECT=%PROJ%"
) else (
  echo [WARN] No active project. Run agent.cmd ^<project^> first.
)

rem --- Start the shared RAG servers and index the active project if needed ---
"%PY%" "%GS_ROOT%tools\rag_sync.py" --quiet

echo.
pi -p --no-session %* < nul
