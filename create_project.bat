@echo off
REM ================================================================
REM  Activity Tracker: создание структуры проекта
REM  Запусти этот скрипт в папке, где хочешь создать проект.
REM  Например: C:\Users\ТвоёИмя\Projects\
REM ================================================================

echo.
echo === Создаём activity-tracker ===
echo.

REM Создаём корневую папку и переходим в неё
mkdir activity-tracker
cd activity-tracker

REM --- Общие папки ---
mkdir docs
mkdir shared\api-types
mkdir .github\workflows

REM --- AGENT ---
mkdir agent\src\collectors
mkdir agent\src\transport
mkdir agent\src\aggregator
mkdir agent\src\storage
mkdir agent\src\core
mkdir agent\src\utils
mkdir agent\tests
mkdir agent\scripts

REM --- SERVER ---
mkdir server\src\api\v1
mkdir server\src\api\ws
mkdir server\src\services
mkdir server\src\models
mkdir server\src\db\migrations\versions
mkdir server\src\workers
mkdir server\tests

REM --- DASHBOARD ---
mkdir dashboard\src\api
mkdir dashboard\src\hooks
mkdir dashboard\src\pages
mkdir dashboard\src\components\Timeline
mkdir dashboard\src\components\Charts
mkdir dashboard\src\store
mkdir dashboard\src\types
mkdir dashboard\src\utils
mkdir dashboard\public

REM --- BROWSER EXTENSION ---
mkdir browser-extension\src\background
mkdir browser-extension\src\popup
mkdir browser-extension\src\options
mkdir browser-extension\src\content
mkdir browser-extension\src\shared
mkdir browser-extension\tests

REM --- Python __init__.py файлы ---
REM (Без них Python не видит папки как пакеты)
echo. > agent\__init__.py
echo. > agent\src\__init__.py
echo. > agent\src\collectors\__init__.py
echo. > agent\src\transport\__init__.py
echo. > agent\src\aggregator\__init__.py
echo. > agent\src\storage\__init__.py
echo. > agent\src\core\__init__.py
echo. > agent\src\utils\__init__.py
echo. > agent\tests\__init__.py

echo. > server\__init__.py
echo. > server\src\__init__.py
echo. > server\src\api\__init__.py
echo. > server\src\api\v1\__init__.py
echo. > server\src\api\ws\__init__.py
echo. > server\src\services\__init__.py
echo. > server\src\models\__init__.py
echo. > server\src\db\__init__.py
echo. > server\src\workers\__init__.py
echo. > server\tests\__init__.py

REM --- Инициализируем Git ---
git init

echo.
echo === Готово! ===
echo Структура создана в: %cd%
echo Открой эту папку в PyCharm: File - Open - %cd%
echo.
echo Следующий шаг: создай файлы README.md, .gitignore и контракты.
echo.
pause
