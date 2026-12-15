@echo off
setlocal
pushd "%~dp0..\..\..\.." || exit /b 1
set "OUT=.work\komp112\actor260"
if not exist "%OUT%" mkdir "%OUT%" || goto :failed
set "TEMP=%CD%\%OUT%"
set "TMP=%TEMP%"
set "SCENE=testcases\tools\komp-scene"
set "MOD=..\OblivionRemastered\github\mods\KrinikOblivionNPCManager"
set "PATH=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer;%PATH%"
if not defined VSCMD_VER call "%ProgramFiles%\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
if /I not "%VSCMD_ARG_TGT_ARCH%"=="x64" goto :failed
set "ASAN_OPTIONS=halt_on_error=1:alloc_dealloc_mismatch=1"
python -B -I -X utf8 "%SCENE%\actor241\profiles.py" "%OUT%\profiles.inc" || goto :failed
python -B -I -X utf8 "%SCENE%\actor252\catalogue.py" "%OUT%\catalogue.inc" || goto :failed
call :build actor252 lifetime || goto :failed
"%OUT%\lifetime.exe" || goto :failed
call :build actor241 prepare || goto :failed
"%OUT%\prepare.exe" || goto :failed
call :build actor252 population || goto :failed
"%OUT%\population.exe" || goto :failed
call :build actor252 values || goto :failed
"%OUT%\values.exe" --native > "%OUT%\numbers.txt" || goto :failed
rem Sorted 420 complete native inputs from the independent 257 comparison.
python -B -I -c "import hashlib,pathlib,sys; rows=pathlib.Path(sys.argv[1]).read_text('ascii').splitlines(); sys.exit(0 if hashlib.sha256('\n'.join(sorted(rows)).encode()).hexdigest()=='503fe4de85f76668ec0b106d3d7c533ba94228d2fb36a70fed9f530fba4094c0' else 1)" "%OUT%\numbers.txt" || goto :failed
echo PASS isolated manager under ASan
popd
exit /b 0

:build
cl /nologo /std:c++20 /utf-8 /EHsc /O1 /MD /W4 /WX /fsanitize=address /Zi /Fd"%OUT%\%2.pdb" /I"%MOD%" /I"%OUT%" /Fo"%OUT%\%2.obj" /Fe:"%OUT%\%2.exe" "%SCENE%\%1\%2.cpp" /link /INCREMENTAL:NO /PDB:"%OUT%\%2-link.pdb"
exit /b %ERRORLEVEL%

:failed
echo FAIL isolated manager under ASan
popd
exit /b 1
