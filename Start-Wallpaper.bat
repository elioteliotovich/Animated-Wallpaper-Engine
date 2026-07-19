@echo off
chcp 65001 > nul
echo Проверка окружения программы...

:: Проверяем, установлен ли Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python не найден на компьютере!
    echo Сейчас откроется стандартное окно установки.
    echo ВАЖНО: В самом низу окна установки ОБЯЗАТЕЛЬНО поставьте галочку "Add python.exe to PATH", а затем нажмите "Install Now".
    echo.
    pause
    winget install Python.Python.3.11 --accept-package-agreements --accept-source-agreements
    echo.
    echo Если установка завершена, закройте это окно и запустите "Запуск.bat" заново!
    pause
    exit
)

:: Установка библиотек, если их нет
echo Проверка и установка библиотек...
pip install PyQt6 pywin32 --quiet

:: НАДЕЖНЫЙ ЗАПУСК В ФОНЕ (Отвязываем процесс от текущей консоли)
echo Запуск анимированных обоев...
start "" cmd /c "cd /d "%~dp0" && start pythonw.exe Main.py"
exit