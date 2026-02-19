"""
Тестовый скрипт: проверяет что окружение настроено правильно.

Как запустить:
  cd agent
  python tests/check_setup.py

Если видишь "ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ" — можно работать дальше.
Если видишь ошибку — читай что написано, там будет подсказка.
"""

import sys


def check_python_version():
    """Проверяем что Python 3.10+"""
    # sys.version_info — кортеж (major, minor, micro)
    # Например: (3, 11, 5) для Python 3.11.5
    major = sys.version_info.major  # 3
    minor = sys.version_info.minor  # 11
    print(f"  Python {major}.{minor}.{sys.version_info.micro}", end="")

    if major == 3 and minor >= 10:
        print(" ✅")
        return True
    else:
        print(" ❌ Нужен Python 3.10 или новее!")
        return False


def check_import(module_name, pip_name=None):
    """
    Пробуем импортировать модуль.
    module_name — имя для import (например "psutil")
    pip_name — имя в pip, если отличается (например "pywin32")
    """
    display_name = pip_name or module_name
    try:
        __import__(module_name)
        print(f"  {display_name} ✅")
        return True
    except ImportError:
        print(f"  {display_name} ❌ — выполни: pip install {display_name}")
        return False


def check_project_structure():
    """Проверяем что ключевые папки существуют"""
    from pathlib import Path

    # Определяем корень проекта (на 2 уровня выше этого файла)
    # Этот файл: agent/tests/check_setup.py
    # agent_dir:  agent/
    # root_dir:   activity-tracker/
    this_file = Path(__file__).resolve()
    agent_dir = this_file.parent.parent
    root_dir = agent_dir.parent

    folders_to_check = [
        agent_dir / "src" / "collectors",
        agent_dir / "src" / "transport",
        agent_dir / "src" / "core",
        agent_dir / "src" / "utils",
        root_dir / "shared" / "api-types",
        root_dir / "docs",
    ]

    all_ok = True
    for folder in folders_to_check:
        relative = folder.relative_to(root_dir)
        if folder.exists():
            print(f"  {relative} ✅")
        else:
            print(f"  {relative} ❌ — папка не найдена!")
            all_ok = False

    return all_ok


def check_init_files():
    """Проверяем что __init__.py на месте"""
    from pathlib import Path

    this_file = Path(__file__).resolve()
    agent_src = this_file.parent.parent / "src"

    packages = [
        agent_src,
        agent_src / "collectors",
        agent_src / "transport",
        agent_src / "aggregator",
        agent_src / "storage",
        agent_src / "core",
        agent_src / "utils",
    ]

    all_ok = True
    for pkg in packages:
        init_file = pkg / "__init__.py"
        relative = pkg.relative_to(agent_src.parent)
        if init_file.exists():
            print(f"  {relative}/__init__.py ✅")
        else:
            print(f"  {relative}/__init__.py ❌ — файл отсутствует!")
            all_ok = False

    return all_ok


# ========================================
#  Главная часть: запускаем все проверки
# ========================================
if __name__ == "__main__":
    print()
    print("=" * 50)
    print("  ПРОВЕРКА ОКРУЖЕНИЯ ACTIVITY-TRACKER")
    print("=" * 50)
    print()

    results = []

    # --- Проверка 1: Python ---
    print("1. Python:")
    results.append(check_python_version())
    print()

    # --- Проверка 2: Библиотеки ---
    print("2. Библиотеки:")
    results.append(check_import("psutil"))
    results.append(check_import("yaml", "PyYAML"))
    results.append(check_import("requests"))
    results.append(check_import("pytest"))

    # pywin32 импортируется как "win32api", не как "pywin32"
    if sys.platform == "win32":
        results.append(check_import("win32api", "pywin32"))
    else:
        print("  pywin32 ⏭️  (пропущено — не Windows)")
    print()

    # --- Проверка 3: Структура проекта ---
    print("3. Структура папок:")
    results.append(check_project_structure())
    print()

    # --- Проверка 4: __init__.py ---
    print("4. Файлы __init__.py:")
    results.append(check_init_files())
    print()

    # --- Итог ---
    print("=" * 50)
    if all(results):
        print("  ✅ ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ — можно работать!")
    else:
        print("  ❌ Есть проблемы — исправь ошибки выше.")
    print("=" * 50)
    print()