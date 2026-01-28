from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def show_home_page(request: HttpRequest) -> HttpResponse:
    return render(request, 'common/home-page.html')