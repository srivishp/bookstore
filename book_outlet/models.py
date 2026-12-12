from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.
# % If the structure/schema of the model(title, rating etc...) is changed then we have to run makemigrations & migrate again in the terminal

# Creating an Address class to show One-to-One relationship
class Address(models.Model):
    street = models.CharField(max_length=80)
    pin_code = models.CharField(max_length=6)
    city = models.CharField(max_length=80)
    country = models.CharField(max_length=80)


# We are creating another class for Author
# Stores Author data with a One-to-Many relationship with books.


class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def full_name(self):
        # This method below will display the names properly or else it just shows Author (object) instead of names
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name()


class Book(models.Model):

    title = models.CharField(max_length=80)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])

    # >  We are setting author to be a foreign key
    # # Value inserted here is a pointer at an entry in the Author table.
    # % This is a one to many relationship. One author can have many books, but a book can only have one author.
    # Here, on_delete handles deletions of an author.
    # If an author is deleted, we can either delete all their books or set the author to null. We will set it to CASCADE.
    # ? related_name tells django what class we are relating Author to. If nothing is set Django by default does "book_set"
    # ? Takes lowercase of class name and appends _set to it. In the shell we can do, jrr.books and we get list of books by jrr tolkien
    # Of course we need to set jrr = Author.objects.get(...) before we run this
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, null=True, related_name="books")
    isBestSelling = models.BooleanField(default=False)

    slug = models.SlugField(default="", blank=True, null=False, db_index=True)

    def get_absolute_url(self):

        return reverse("book-detail", args=[self.slug])

    def __str__(self):
        return f"{self.title}"
