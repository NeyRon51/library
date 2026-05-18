from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Book, History, Review, Favorite

def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.user.is_authenticated:
        History.objects.get_or_create(user=request.user, book=book)
    
    if request.method == "POST" and request.user.is_authenticated:
        text = request.POST.get('review_text')
        if text:
            Review.objects.create(book=book, user=request.user, text=text)
            return redirect('book_detail', pk=pk)
            
    return render(request, 'library/book_detail.html', {'book': book})

def add_to_favorite(request, pk):
    if request.user.is_authenticated:
        book = get_object_or_404(Book, pk=pk)
        Favorite.objects.get_or_create(user=request.user, book=book)
    return redirect('book_detail', pk=pk)

def download_pdf(request, pk):
    book = get_object_or_404(Book, pk=pk)
    content = f"<h1>{book.title}</h1><p>Автор: {book.author}</p><p>Опис: {book.summary}</p><script>window.print();</script>"
    return HttpResponse(content)

def history_list(request):
    history = History.objects.filter(user=request.user).order_by('-viewed_at') if request.user.is_authenticated else []
    return render(request, 'library/history.html', {'history': history})