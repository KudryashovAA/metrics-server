@echo off
echo ========================================
echo Сборка документации Metrics Server
echo ========================================
echo.

cd docs

echo Генерация HTML документации...
sphinx-build -b html source build/html

if %errorlevel% == 0 (
    echo.
    echo ========================================
    echo УСПЕХ! Документация создана!
    echo ========================================
    echo.
    echo Откройте файл:
    echo %cd%\build\html\index.html
    echo.
    
    REM Открыть документацию в браузере
    start build\html\index.html
) else (
    echo.
    echo ОШИБКА при создании документации!
    echo Проверьте установку Sphinx: pip install sphinx
)

cd ..
pause