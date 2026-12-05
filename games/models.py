
from django.db import models


class Game(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    genre = models.CharField(max_length=50)
    image = models.URLField(blank=True)

    game_file = models.FileField(
        upload_to='games/',
        blank=True
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"


class GameScreenshot(models.Model):
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='screenshots'
    )

    image = models.ImageField(
        upload_to='screenshots/'
    )

    def __str__(self):
        return f"Скриншот — {self.game.title}"

    class Meta:
        verbose_name = "Скриншот"
        verbose_name_plural = "Скриншоты"
        ordering = ['id']
