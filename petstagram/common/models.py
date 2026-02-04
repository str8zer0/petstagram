from django.db import models


class Comment(models.Model):
    text = models.TextField(max_length=300)
    date_time_of_publication = models.DateTimeField(auto_now_add=True)
    to_photo = models.ForeignKey('photos.Photo', on_delete=models.CASCADE, related_name='comments')

    def __str__(self):
        return f'{self.id} {self.text[:15]}...'


class Like(models.Model):
    to_photo = models.ForeignKey('photos.Photo', on_delete=models.CASCADE, related_name='likes')

    def __str__(self):
        return f'{self.id} {self.to_photo.id}'
