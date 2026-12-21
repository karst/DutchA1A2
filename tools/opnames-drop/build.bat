@echo off
rem Builds dist\opnames-ingest.exe (one file, no console window).
rem Needs: Python 3.10+ from python.org (with tcl/tk, the default) and, for bundling, ffmpeg.exe.
rem ffmpeg: put ffmpeg.exe in tools\opnames-drop\vendor\ (preferred), or have it on PATH.
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"

set "PY=python"
where py >nul 2>nul && set "PY=py -3"
if not exist ".venv\Scripts\python.exe" (
  echo Creating .venv ...
  %PY% -m venv .venv || goto :fail
)
set "VPY=%~dp0.venv\Scripts\python.exe"
"%VPY%" -m pip install --disable-pip-version-check -q -r requirements.txt || goto :fail

echo Running the checks ...
"%VPY%" tests\test_pipeline.py || goto :fail

set "FF="
if exist "%~dp0vendor\ffmpeg.exe" set "FF=%~dp0vendor\ffmpeg.exe"
if not defined FF for /f "delims=" %%i in ('where ffmpeg 2^>nul') do if not defined FF set "FF=%%i"
set "FFARG="
if not defined FF goto :noff
for %%A in ("!FF!") do set "FFSIZE=%%~zA"
if !FFSIZE! LSS 1000000 (
  echo WARNING: !FF! looks like a launcher shim, not ffmpeg itself - not bundled.
  echo          Put the real ffmpeg.exe in vendor\ to bundle it.
  goto :noff
)
echo Bundling ffmpeg: !FF!
set FFARG=--add-binary "!FF!;ffmpeg"
goto :build
:noff
echo NOTE: building without ffmpeg. Put ffmpeg.exe next to opnames-ingest.exe or set "ffmpeg" in opnames.config.json.

:build
"%VPY%" -m PyInstaller --noconfirm --clean --onefile --windowed --noupx --name opnames-ingest ^
  --collect-all customtkinter --collect-all tkinterdnd2 ^
  --hidden-import scipy.signal --hidden-import wave ^
  --exclude-module matplotlib --exclude-module pandas --exclude-module PyQt5 --exclude-module IPython ^
  --add-data "%~dp0..\audio\import_studio.py;bundled" !FFARG! ^
  --distpath "%~dp0dist" --workpath "%~dp0build" --specpath "%~dp0build" ^
  "%~dp0opnames_ingest.py" || goto :fail

echo.
echo Done: %~dp0dist\opnames-ingest.exe
echo The first start writes opnames.config.json next to it.
exit /b 0

:fail
echo.
echo Build failed.
exit /b 1
