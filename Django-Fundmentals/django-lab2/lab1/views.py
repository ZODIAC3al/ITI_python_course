from django.shortcuts import render , redirect
from django.views.generic.edit import CreateView ,UpdateView , DeleteView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from .models import Book

# Create your views here.
def index(request):
    return render(request , 'index.html')
class CreateBookView(CreateView):
    model = Book
    fields = ['title', 'pages', 'desc', 'rate']
    template_name = 'create_book.html'
    success_url = '/'

class BookListView(ListView):
    model = Book
    paginate_by = 3
    template_name = 'all_books.html'
    

class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'
    
class BookUpdateView(UpdateView):
    model = Book
    fields = ['title', 'pages', 'desc', 'rate']
    template_name = 'update_book.html'
    success_url = '/'

class BookDeleteView(DeleteView):
    model = Book
    template_name = 'delete_book.html'
    success_url = '/'
