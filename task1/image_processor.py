from PIL import Image, ImageFilter, ImageDraw, ImageFont

class ImageProcessor:
    def __init__(self, image):
        self.image = image
    
    def apply_contour(self):
        """Фильтр CONTOUR (Вариант 3)"""
        if self.image:
            self.image = self.image.filter(ImageFilter.CONTOUR)
            return True
        return False
    
    def add_text_center(self):
        """Текст 'Вариант 3' в центр (Вариант 3)"""
        if self.image:
            draw = ImageDraw.Draw(self.image)
            try:
                font = ImageFont.truetype("arial.ttf", 30)
            except:
                font = ImageFont.load_default()
            
            text = "Вариант 3"
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            img_width, img_height = self.image.size
            x = (img_width - text_width) // 2
            y = (img_height - text_height) // 2
            
            draw.text((x, y), text, font=font, fill="white")
            return True
        return False
    
    def get_image(self):
        return self.image