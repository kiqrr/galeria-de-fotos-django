from django.db import models

# Create your models here.

class Photo(models.Model):
    CATEGORIAS = [
        ('games', 'Games'),
        ('reais', 'Reais'),
        ('anime', 'Anime')
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(
        "Imagem",
        upload_to='photos/',
        blank=True,
        null=True
    )
    categoria = models.CharField(
        "Categoria",
        max_length=20,
        choices=CATEGORIAS,
        default='foto'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    class Meta():
        verbose_name = "Foto"
        verbose_name_plural = "Fotos"
        ordering = ['-created_at']