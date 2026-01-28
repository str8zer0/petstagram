from django.urls import path
from petstagram.photos import views

app_name = 'photos'

urlpatterns = [
    path('add/', views.add_photo, name='add'),
    path('<int:pk>/', views.show_photo_details, name='details'),
    path('<int:pk>/edit/', views.edit_photo, name='edit'),
]