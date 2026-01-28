from django.urls import path, include
from petstagram.accounts import views

app_name = 'accounts'

profile_patterns = [
    path('', views.show_profile_details, name='details'),
    path('edit/', views.edit_profile, name='edit'),
    path('delete/', views.delete_profile, name='delete'),
]

urlpatterns = [
    path('register/', views.register, name='register' ),
    path('login/', views.login, name='login' ),
    path('profile/<int:pk>/', include(profile_patterns)),
]