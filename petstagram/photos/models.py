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
