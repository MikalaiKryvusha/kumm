@echo off
rem build.cmd <output folder>   compiles game_sound.exe with the installed Visual Studio
setlocal
if "%~1"=="" exit /b 2
for /f "usebackq delims=" %%v in (`"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VS=%%v
call "%VS%\VC\Auxiliary\Build\vcvars64.bat" >nul || exit /b 1
if not exist "%~1" mkdir "%~1"
cl /nologo /std:c++20 /utf-8 /EHsc /O2 /MT /W4 /WX "%~dp0game_sound.cpp" /Fo"%~1\\" /Fe"%~1\game_sound.exe" /link ole32.lib mmdevapi.lib
