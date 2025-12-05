from PIL import Image
import os

class ImageHandler:
    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None
    
    def load(self):
        try:
            self.image = Image.open(self.image_path)
            return True
        except:
            return False
    
    def thumbnail_200(self):
        """Thumbnail 200x200 (Вариант 3)"""
        if self.image:
            self.image.thumbnail((200, 200))
            return True
        return False
    
    def save_as(self, new_name):
        """Сохранить с новым именем (Вариант 3)"""
        if self.image:
            self.image.save(new_name)
            return True
        return False
    
    def get_image(self):
        return self.image