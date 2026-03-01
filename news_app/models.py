from django.db import models

class Category(models.Model):
    name = models.CharField("Категория атауы", max_length=100)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField("Жаналыктын такырыбы", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    descriprion = models.TextField("Сипаттамасы", )
    image_url = models.CharField("Суреттын URL сылтемесы", max_length=500)
    created_at = models.DateTimeField("Жариялау уакыты мен куны", auto_now_add=True)

    def __str__(self):
        return self.title



