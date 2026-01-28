from django.urls import path
from petstagram.common import views

app_name = 'common'

urlpatterns = [
    path('', views.show_home_page, name='home'),
]