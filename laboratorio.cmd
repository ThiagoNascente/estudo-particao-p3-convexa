@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>nul
    if errorlevel 1 (
        python -m venv .venv || goto :erro
    ) else (
        py -3 -m venv .venv || goto :erro
    )
)
if not exist "sandbox\" mkdir sandbox || goto :erro
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r requirements.txt || goto :erro
".venv\Scripts\python.exe" -m laboratorio %*
set "RESULTADO=%ERRORLEVEL%"
popd
exit /b %RESULTADO%

:erro
echo Falha ao preparar o laboratorio. Verifique o Python e a instalacao das dependencias.
popd
exit /b 1
