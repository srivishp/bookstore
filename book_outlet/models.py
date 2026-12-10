from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.

# We are creating another class for Author


class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)


class Book(models.Model):

    title = models.CharField(max_length=80)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])

    # >  We are setting author to be a foreign key
    # # Value inserted here is a pointer at an entry in the Author table.
    # % This is a one to many relationship. One author can have many books, but a book can only have one author.
    # Here, on_delete handles deletions of an author.
    # If an author is deleted, we can either delete all their books or set the author to null. We will set it to CASCADE.
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, null=True)
    isBestSelling = models.BooleanField(default=False)

    slug = models.SlugField(default="", blank=True, null=False, db_index=True)

    def get_absolute_url(self):

        return reverse("book-detail", args=[self.slug])

    def __str__(self):
        return f"{self.title}"
