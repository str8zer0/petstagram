from django.contrib import admin
from petstagram.photos.models import Photo, Comment, Like


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('id', 'date_of_publication', 'description', 'get_tagged_pets')

    @staticmethod
    def get_tagged_pets(obj):
        return ', '.join([pet.name for pet in obj.tagged_pets.all()])


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'date_time_of_publication', 'to_photo')


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'to_photo')