@rem Case 270. Run from the KUMM root: testcases\tools\komp-scene\actor270\build.cmd <folder with registration.hpp> [output exe]
@setlocal
@set "MODS=%~1"
@set "OUT=%~2"
@if "%OUT%"=="" set "OUT=.work\creatures\registry.exe"
@if not exist "%MODS%\registration.hpp" (echo registration.hpp not found in "%MODS%" & exit /b 1)
@call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul || exit /b 1
cl /nologo /std:c++20 /utf-8 /EHsc /O2 /MD /W4 /WX /I"%MODS%" /Fo"%OUT%.obj" /Fe:"%OUT%" "%~dp0registry.cpp" /link /Brepro || exit /b 1
"%OUT%"
