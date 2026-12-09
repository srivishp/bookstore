from django.shortcuts import render, get_object_or_404
from .models import Book
from django.db.models import Avg

# Create your views here.


def index(request):
    # We don't want to repeat queries to the DB as it affects performance
    books = Book.objects.all()  # query set
    num_books = books.count()
    # Avg is a constructor here
    avg_rating = books.aggregate(Avg("rating"))
    return render(request, "book_outlet/index.html", {
        "books": books,
        "total_number_of_books": num_books,
        "average_rating": avg_rating
    })


def book_detail(request, slug):
    # pk means primary key
    # try:
    #     book = Book.objects.get(pk=id)
    # except:
    #     raise Http404()
    book = get_object_or_404(Book, slug=slug)
    return render(request, "book_outlet/book_detail.html", {
        "title": book.title,
        "rating": book.rating,
        "author": book.author,
        "isBestSelling": book.isBestSelling,
    })
