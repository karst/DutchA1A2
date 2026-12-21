@echo off
rem Builds dist\opnames-ingest.exe (one file, no console window).
rem Needs: Python 3.10+ from python.org (with tcl/tk, the default) and, for bundling, ffmpeg.exe.
rem ffmpeg: put ffmpeg.exe in tools\opnames-drop\vendor\ (preferred), or have it on PATH.
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"

rem Find a real Python: the py launcher, or python on PATH. The Microsoft Store shortcut "python" doesn't count.
set "PY="
py -3 -c "import sys" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys" >nul 2>nul && set "PY=python"
if not defined PY goto :nopython
%PY% -c "import tkinter" >nul 2>nul || goto :notk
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
rem The old .exe must be replaceable: Windows locks it while the app (or one of its workers) runs.
if not exist "%~dp0dist\opnames-ingest.exe" goto :pyi
del "%~dp0dist\opnames-ingest.exe" >nul 2>nul
if not exist "%~dp0dist\opnames-ingest.exe" goto :pyi
echo.
echo dist\opnames-ingest.exe is in use, so it can't be replaced.
echo Close opnames-ingest, end any "opnames-ingest.exe" in Task Manager (Ctrl+Shift+Esc),
echo wait a few seconds (a virus scanner may be checking it) and run build.bat again.
goto :fail

:pyi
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
pause
exit /b 0

:nopython
echo Python is not installed (the "python" command only opens the Microsoft Store).
echo Install Python 3.12 or newer from https://www.python.org/downloads/windows/
echo with the default options, then run build.bat again.
goto :fail

:notk
echo This Python has no Tk (needed for the window). Reinstall Python from python.org
echo and keep "tcl/tk and IDLE" ticked, then run build.bat again.
goto :fail

:fail
echo.
echo Build failed.
pause
exit /b 1
