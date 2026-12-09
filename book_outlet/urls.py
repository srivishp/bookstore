from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    # the arg used in book_detail in views.py must be used here. So, id.
    path("<slug:slug>", views.book_detail, name="book-detail"),
]
