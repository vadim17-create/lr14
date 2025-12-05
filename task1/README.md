# LR14 - Обработка изображений

## Задание 1 (Вариант 3)

### Требования к классам:

#### ImageHandler
- Метод `thumbnail_200()` - уменьшение до 200x200
- Метод `save_as()` - сохранение с новым именем

#### ImageProcessor
- Метод `apply_contour()` - фильтр CONTOUR
- Метод `add_text_center()` - текст "Вариант 3" в центр

### Запуск:
1. Установите зависимости: `pip install -r requirements.txt`
2. Положите архив `картинки_для_лабы.rar` в папку с программой
3. Запустите: `python main.py`
4. Результаты будут в папке `results/`

### Структура:
- `image_handler.py` - класс ImageHandler
- `image_processor.py` - класс ImageProcessor  
- `main.py` - основной скрипт
- `requirements.txt` - зависимости