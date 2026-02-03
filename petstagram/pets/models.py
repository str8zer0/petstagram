from django.db import models
from django.utils.text import slugify


class Pet(models.Model):
    name = models.CharField(max_length=30)
    personal_pet_photo = models.URLField()
    date_of_birth = models.DateField(blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True, editable=False)

    def save(self, *args, **kwargs):
        new_id = self.id is None
        old_name = None
        if not new_id:
            old_name = type(self).objects.get(id=self.id).name
        super().save(*args, **kwargs)

        if new_id and old_name != self.name:
            self.slug = slugify(f'{self.name}-{self.id}')
            super().save(update_fields=['slug'])

    def __str__(self):
        return self.name