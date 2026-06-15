from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Book

def index(request):
    return render(request, 'index.html')

def book_create(request):
    if request.method == 'POST':
        book_id = request.POST.get('book_id')
        title = request.POST.get('title')
        pages = request.POST.get('pages')
        
        if book_id:
            book = Book.get(int(book_id))
            if book:
                book.title = title
                book.pages = int(pages)
                book.save()
        else:
            Book(title=title, pages=int(pages)).save()
        return redirect('all_books')
    return render(request, 'create_book.html')

def book_list(request):
    books = Book.all()
    paginator = Paginator(books, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'all_books.html', {'object_list': books, 'page_obj': page_obj})

def book_detail(request, pk):
    book = Book.get(pk)
    return render(request, 'book_detail.html', {'object': book})

def book_update(request, pk):
    book = Book.get(pk)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.pages = int(request.POST.get('pages'))
        book.save()
        return redirect('all_books')
    return render(request, 'update_book.html', {'object': book})

def book_delete(request, pk):
    book = Book.get(pk)
    if book is None:
        return redirect('all_books')
    if request.method == 'POST':
        book.delete()
        return redirect('all_books')
    return render(request, 'delete_book.html', {'object': book})