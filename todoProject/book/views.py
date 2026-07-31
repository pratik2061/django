from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm
# Create your views here.


#Read Operations
def book_list(request):
    books = Book.objects.all()
    return render(request, 'book/book.html', {'books': books})

#Read Operation with unique Id 
def Book_detail(request,id):
    book = get_object_or_404(Book, pk=id)
    return render(request, 'book/book_detail.html', {'book': book})

#CREATE operation
def Book_create(request):
    if request.method =='POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book')
    else:
        form = BookForm()
    return render(request, 'book/book_form.html', {'form': form})


#Update Operation
def Book_update(request,id):
    book= get_object_or_404(Book,pk=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book')
    else:
        form =BookForm(instance=book)
    return render(request, 'book/book_form.html', {'form': form})

#Delete operation
def Book_delete(request,id):
    book= get_object_or_404(Book,pk=id)
    if request.method == 'POST':
        book.delete()
        return redirect('book')
    return render(request, 'book/book_delete.html', {'book': book})
