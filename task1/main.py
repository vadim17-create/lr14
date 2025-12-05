"""
main.py - Основной скрипт для задания LR14 (Вариант 3)
Обработка изображений: создание thumbnail 200x200, фильтр CONTOUR, текст "Вариант 3"
"""

from image_handler import ImageHandler
from image_processor import ImageProcessor
import os
import sys

def check_images_folder():
    """Проверяет папку images и предлагает решения"""
    
    print("🔍 Проверка наличия изображений...")
    
    # Вариант 1: Папка images существует и содержит файлы
    if os.path.exists("images"):
        images = []
        for file in os.listdir("images"):
            if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.gif')):
                images.append(os.path.join("images", file))
        
        if images:
            print(f"✅ Найдено {len(images)} изображений в папке 'images/'")
            return images
    
    # Вариант 2: Архив лежит рядом
    print("\n📦 Ищу архив с изображениями...")
    archive_files = []
    
    for file in os.listdir("."):
        if "картинки" in file.lower() and ("лабы" in file.lower() or "лаба" in file.lower()):
            archive_files.append(file)
        elif file.lower().endswith(('.rar', '.zip', '.7z')):
            archive_files.append(file)
    
    if archive_files:
        print(f"📦 Найден архив: {archive_files[0]}")
        print("\n❓ Выберите действие:")
        print("1. Распаковать архив автоматически (нужен установленный архиватор)")
        print("2. Распаковать вручную в папку 'images/' и продолжить")
        print("3. Выйти из программы")
        
        choice = input("\nВаш выбор (1/2/3): ").strip()
        
        if choice == "1":
            # Пробуем распаковать
            return extract_archive(archive_files[0])
        elif choice == "2":
            print("\n📁 Распакуйте архив '{}' в папку 'images/'".format(archive_files[0]))
            print("📁 Затем перезапустите программу")
            input("Нажмите Enter для выхода...")
            sys.exit(0)
        else:
            sys.exit(0)
    
    # Вариант 3: Ничего нет
    print("\n❌ Изображения не найдены!")
    print("\n📋 ИНСТРУКЦИЯ:")
    print("1. Распакуйте архив 'картинки_для_лабы.rar' в папку 'images/'")
    print("2. Или положите изображения прямо в папку 'images/'")
    print("3. Запустите программу снова")
    
    input("\nНажмите Enter для выхода...")
    return []

def extract_archive(archive_path):
    """Пытается распаковать архив"""
    print(f"\n🔄 Попытка распаковать {archive_path}...")
    
    try:
        # Пробуем разные методы распаковки
        if archive_path.lower().endswith('.zip'):
            import zipfile
            with zipfile.ZipFile(archive_path, 'r') as zip_ref:
                zip_ref.extractall("images")
            print("✅ ZIP архив распакован")
            
        elif archive_path.lower().endswith('.rar'):
            print("❌ Для RAR архивов требуется библиотека 'rarfile'")
            print("📦 Установите: pip install rarfile")
            print("📁 Или распакуйте архив вручную в папку 'images/'")
            return []
            
        else:
            print(f"❌ Формат архива не поддерживается: {archive_path}")
            print("📁 Распакуйте архив вручную в папку 'images/'")
            return []
            
    except Exception as e:
        print(f"❌ Ошибка распаковки: {e}")
        print("📁 Распакуйте архив вручную в папку 'images/'")
        return []
    
    # Получаем список распакованных изображений
    images = []
    for root, dirs, files in os.walk("images"):
        for file in files:
            if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.gif')):
                images.append(os.path.join(root, file))
    
    return images

def create_test_image():
    """Создает тестовое изображение если нет других"""
    from PIL import Image, ImageDraw
    
    os.makedirs("images", exist_ok=True)
    test_path = "images/test_image.jpg"
    
    img = Image.new('RGB', (800, 600), color='navy')
    draw = ImageDraw.Draw(img)
    
    # Рисуем фигуры
    draw.rectangle([100, 100, 700, 500], outline='yellow', width=5)
    draw.ellipse([200, 200, 600, 400], fill='lightblue')
    
    # Текст
    draw.text((300, 300), "LR14 Test Image", fill='black')
    
    img.save(test_path)
    print(f"📸 Создано тестовое изображение: {test_path}")
    
    return [test_path]

def process_single_image(image_path, index, total):
    """Обрабатывает одно изображение по всем требованиям"""
    filename = os.path.basename(image_path)
    print(f"\n{'─' * 50}")
    print(f"📸 [{index}/{total}] Обработка: {filename}")
    print('─' * 50)
    
    try:
        # ===== ШАГ 1: ImageHandler - загрузка =====
        print("1️⃣ Загрузка изображения...")
        handler = ImageHandler(image_path)
        if not handler.load():
            print("   ❌ Не удалось загрузить")
            return False
        
        # ===== ШАГ 2: Thumbnail 200x200 =====
        print("2️⃣ Создание thumbnail 200x200...")
        if handler.thumbnail_200():
            thumb_name = f"{os.path.splitext(filename)[0]}_thumb.jpg"
            thumb_path = os.path.join("results", thumb_name)
            handler.save_as(thumb_path)
            print(f"   ✅ Сохранен: {thumb_name}")
        else:
            print("   ❌ Ошибка создания thumbnail")
        
        # ===== ШАГ 3: Загрузка оригинала для обработки =====
        print("3️⃣ Загрузка оригинала для обработки...")
        handler = ImageHandler(image_path)
        handler.load()
        
        # ===== ШАГ 4: ImageProcessor - обработка =====
        print("4️⃣ Обработка ImageProcessor...")
        processor = ImageProcessor(handler.get_image())
        
        # Фильтр CONTOUR
        if processor.apply_contour():
            print("   ✅ Фильтр CONTOUR применен")
        
        # Текст "Вариант 3"
        if processor.add_text_center():
            print("   ✅ Текст 'Вариант 3' добавлен")
        
        # ===== ШАГ 5: Сохранение результата =====
        print("5️⃣ Сохранение результата...")
        handler.image = processor.get_image()
        final_name = f"{os.path.splitext(filename)[0]}_final.jpg"
        final_path = os.path.join("results", final_name)
        handler.save_as(final_path)
        
        print(f"   ✅ Результат сохранен: {final_name}")
        print(f"✅ Изображение {filename} обработано успешно!")
        
        return True
        
    except Exception as e:
        print(f"❌ Критическая ошибка: {e}")
        return False

def main():
    """Основная функция программы"""
    
    print("=" * 60)
    print("       LR14 - ЗАДАНИЕ 1 (Вариант 3)")
    print("  Обработка изображений: Thumbnail + CONTOUR + Текст")
    print("=" * 60)
    
    # Создаем папку для результатов
    os.makedirs("results", exist_ok=True)
    
    # Получаем список изображений
    images = check_images_folder()
    
    # Если нет изображений, создаем тестовое
    if not images:
        print("\n📸 Создаю тестовое изображение...")
        images = create_test_image()
    
    print(f"\n📁 Всего изображений для обработки: {len(images)}")
    print("⏳ Начинаю обработку...\n")
    
    # Обрабатываем каждое изображение
    successful = 0
    failed = 0
    
    for i, img_path in enumerate(images, 1):
        if process_single_image(img_path, i, len(images)):
            successful += 1
        else:
            failed += 1
    
    # Вывод результатов
    print("\n" + "=" * 60)
    print("🎉 ОБРАБОТКА ЗАВЕРШЕНА!")
    print("=" * 60)
    
    print(f"\n📊 РЕЗУЛЬТАТЫ:")
    print(f"   Всего изображений: {len(images)}")
    print(f"   Успешно обработано: {successful}")
    print(f"   С ошибками: {failed}")
    
    print(f"\n📁 РЕЗУЛЬТАТЫ СОХРАНЕНЫ В ПАПКЕ 'results/':")
    print(f"   • *_thumb.jpg    - thumbnail 200x200")
    print(f"   • *_final.jpg    - с фильтром CONTOUR и текстом")
    
    print(f"\n🔧 ТРЕБОВАНИЯ ВЫПОЛНЕНЫ:")
    print(f"   ✅ ImageHandler.thumbnail_200() - thumbnail 200x200")
    print(f"   ✅ ImageHandler.save_as() - сохранение с новым именем")
    print(f"   ✅ ImageProcessor.apply_contour() - фильтр CONTOUR")
    print(f"   ✅ ImageProcessor.add_text_center() - текст 'Вариант 3'")
    
    print(f"\n🚀 Для обработки новых изображений:")
    print(f"   1. Положите их в папку 'images/'")
    print(f"   2. Перезапустите программу")
    
    input("\nНажмите Enter для выхода...")

if __name__ == "__main__":
    try:
        # Проверяем наличие библиотеки Pillow
        from PIL import Image
        main()
    except ImportError:
        print("❌ ОШИБКА: Библиотека Pillow не установлена!")
        print("\n📦 УСТАНОВИТЕ КОМАНДОЙ:")
        print("   pip install Pillow")
        print("\n🔄 После установки перезапустите программу")
        input("\nНажмите Enter для выхода...")