@echo off
cd /d "%~dp0"

python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller

pyinstaller --noconfirm --onefile --windowed --name ExtraerMarcadores --collect-all tkinterdnd2 app.py

echo.
echo Listo. El ejecutable esta en dist\ExtraerMarcadores.exe
echo Puedes mover ese .exe a donde quieras (escritorio, etc.) y borrar build\ y el .spec si quieres limpiar.
pause
