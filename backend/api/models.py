from django.db import models

class Genre(models.Model):
    name = models.CharField("Название жанра", max_length=255)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField("Название фильма", max_length=255)
    photo = models.ImageField(upload_to="movies/", blank=True, null=True, verbose_name="Обложка фильма")
    genre = models.ForeignKey("Genre", on_delete=models.CASCADE, verbose_name="Жанр")
    year = models.PositiveIntegerField(verbose_name="Год")
    director = models.CharField("Режиссер", max_length=255)
    country = models.CharField("Страна", max_length=255)
    description = models.TextField("Оаисание фильма")

    def __str__(self):
        return self.title
