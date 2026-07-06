from django.contrib import admin
from .models import Category, Cast, Movie, Series


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]


@admin.register(Cast)
class CastAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "release_date"]
    search_fields = ["title"]
    filter_horizontal = ["categories", "casts"]
    list_filter = ["categories", "release_date"]


@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "release_date", "seasons"]
    search_fields = ["title"]
    filter_horizontal = ["categories", "casts"]
    list_filter = ["categories", "release_date"]
