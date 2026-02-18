from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse  # <-- this is required
from .models import Book
def home(request):
    books = Book.objects.all()
    output = "<h1>Books List</h1>"
    for book in books:
        output += f"<p>{book.title} by {book.author} - ${book.price}</p>"
    if not books:
        output += "<p>No books available yet.</p>"
    return HttpResponse(output)
def index(request):
    books=Book.objects.all()
    return render(request,"book_outlet/index.html",{
        "books":books
    })

def book_detail(request, id):
  # try:
  #   book = Book.objects.get(pk=id)
  # except:
  #   raise Http404()
  book = get_object_or_404(Book, pk=id)
  return render(request, "book_outlet/book_detail.html", {
    "book":book,
  })
