from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm, ReviewForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg

# Create your views here.


#Read Operations
@login_required
def book_list(request):
    query = request.GET.get('q')
    if query:
        books = Book.objects.filter(Q(title__icontains=query) | Q(author__icontains=query))
    else:
        books = Book.objects.all()
    return render(request, 'book/book.html', {'books': books, 'query': query})

#Read Operation with unique Id 
@login_required
def Book_detail(request,id):
    book = get_object_or_404(Book, pk=id)
    reviews = book.reviews.all().order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            return redirect('book_detail', id=book.id)
    else:
        form = ReviewForm()

    return render(request, 'book/book_detail.html', {
        'book': book,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'form': form,
    })

#CREATE operation
@login_required
def Book_create(request):
    if request.method =='POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect('book')
    else:
        form = BookForm()
    return render(request, 'book/book_form.html', {'form': form})


#Update Operation
@login_required
def Book_update(request,id):
    book= get_object_or_404(Book,pk=id,owner=request.user)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book')
    else:
        form =BookForm(instance=book)
    return render(request, 'book/book_form.html', {'form': form})

#Delete operation
@login_required
def Book_delete(request,id):
    book= get_object_or_404(Book,pk=id,owner=request.user)
    if request.method == 'POST':
        book.delete()
        return redirect('book')
    return render(request, 'book/book_delete.html', {'book': book})
