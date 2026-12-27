@echo off
setlocal
py -m pip install --upgrade pip
py -m pip install pyinstaller
py -m PyInstaller --noconfirm --clean --onefile --windowed --name WhiteListBypass main.py
echo.
echo Build complete. EXE: dist\WhiteListBypass.exe
pause
