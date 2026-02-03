from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def show_photo_details(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'photos/photo-details-page.html', context)


def add_photo(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'photos/photo-add-page.html', context)


def edit_photo(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'photos/photo-edit-page.html', context)