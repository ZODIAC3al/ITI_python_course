from django.urls import path
from .views import *

urlpatterns = [
    path('', index , name='index'),
    path('all' ,BookListView.as_view() , name='all_books'),
    path('add' ,CreateBookView.as_view() , name='new_book'),
    path('book/<int:pk>' ,BookDetailView.as_view() , name='book_detail'),
    path('edit/<int:pk>' ,BookUpdateView.as_view() , name='update_book'),
    path('delete/<int:pk>' ,BookDeleteView.as_view() , name='delete_book'),
    
]