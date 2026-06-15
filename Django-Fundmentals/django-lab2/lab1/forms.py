from django.forms import ModelForm
from .models import Book

class NewBookForm(ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'pages']