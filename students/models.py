from django.db import models

class News(models.Model):
    title = models.CharField(max_length=200)          # Заголовок новости
    content = models.TextField()                      # Текст новости
    group = models.CharField(max_length=50)           # Например, "OT-SOSI313"
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)  # Фото

    def __str__(self):
        return self.title
