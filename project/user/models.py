from django.db import models
from django.contrib.auth.models import User
from PIL import Image


# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='default.jpg', upload_to='profile_pics')
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        
        try:
            if self.image and self.image.name != 'default.jpg':
                img = Image.open(self.image.path)
                print(f"Image size: {img.width}x{img.height}")
                
                if img.height > 300 or img.width > 300:
                    output_size = (300, 300)
                    img.thumbnail(output_size)
                    img.save(self.image.path)
                    print(f"Resized to: {img.width}x{img.height}")
                else:
                    print("Image already smaller than 300x300")
        except Exception as e:
            print(f"Error resizing image: {e}")
