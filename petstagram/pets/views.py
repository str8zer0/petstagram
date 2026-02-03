from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def show_pet_details(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'pets/pet-details-page.html', context)


def add_pet(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'pets/pet-add-page.html', context)


def edit_pet(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'pets/pet-edit-page.html', context)


def delete_pet(request: HttpRequest) -> HttpResponse:
    context = {}
    return render(request, 'pets/pet-delete-page.html', context)