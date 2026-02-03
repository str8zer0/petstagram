from django.core.validators import MinLengthValidator
from django.db import models
from petstagram.photos.validators import FileSizeValidator


class Photo(models.Model):
    photo = models.ImageField(
        validators=[
            FileSizeValidator()
        ],
    )
    description = models.TextField(
        max_length=300,
        validators=[
            MinLengthValidator(10),
        ],
        blank=True,
        null=True
    )
    location = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )
    tagged_pets = models.ManyToManyField(
        'pets.Pet',
        related_name='tagged_photos',
        blank=True
    )
    date_of_publication = models.DateField(auto_now=True)

    def __str__(self):
        return f'{self.id} {self.description[:15]}...'


class Comment(models.Model):
    text = models.TextField(max_length=300)
    date_time_of_publication = models.DateTimeField(auto_now_add=True)
    to_photo = models.ForeignKey(Photo, on_delete=models.CASCADE, related_name='comments')

    def __str__(self):
        return f'{self.id} {self.text[:15]}...'


class Like(models.Model):
    to_photo = models.ForeignKey(Photo, on_delete=models.CASCADE, related_name='likes')

    def __str__(self):
        return f'{self.id} {self.to_photo.id}'
