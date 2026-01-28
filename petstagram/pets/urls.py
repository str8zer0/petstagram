from django.urls import path, include
from petstagram.pets import views

app_name = 'pets'

user_pet_patterns = [
    path('', views.show_pet_details, name='details'),
    path('edit/', views.edit_pet, name='edit'),
    path('delete/', views.delete_pet, name='delete'),
]

urlpatterns = [
    path('add/', views.add_pet, name='add'),
    path('<str:username>/pet/<slug:pet_slug>/', include(user_pet_patterns)),
]