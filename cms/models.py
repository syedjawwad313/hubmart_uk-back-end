from django.db import models

class Banner(models.Model):
    title = models.CharField(max_length=150, blank=True)
    image = models.ImageField(upload_to='banners/')
    link = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    position = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['position', '-created_at']

    def __str__(self):
        return self.title or f"Banner {self.id}"

class Promotion(models.Model):
    title = models.CharField(max_length=200)
    discount_code = models.CharField(max_length=20, unique=True, blank=True, null=True)
    discount_percentage = models.PositiveIntegerField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    image = models.ImageField(upload_to='promotions/', null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.discount_code or 'No Code'}"
