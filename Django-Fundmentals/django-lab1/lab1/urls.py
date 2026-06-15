from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('all', book_list, name='all_books'),
    path('add', book_create, name='new_book'),
    path('book/<int:pk>', book_detail, name='book_detail'),
    path('edit/<int:pk>', book_update, name='update_book'),
    path('delete/<int:pk>', book_delete, name='delete_book'),
]