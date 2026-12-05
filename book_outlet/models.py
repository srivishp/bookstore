from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

# % If the structure/schema of the model(title, rating etc...) is changed then we have to run makemigrations & migrate again in the terminal


class Book(models.Model):
    # Check django docs for the below Fields
    # ? Django will automatically pluralize and create a Books table
    # It will also create an id field automatically
    title = models.CharField(max_length=80)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])
    # null = True says this value can be null. If you don't set it, Django will ask you.
    # blank = True allows the field to be empty
    author = models.CharField(null=True, max_length=30)
    isBestSelling = models.BooleanField(default=False)

    # > This method exists on every class in Python which we are overriding
    # We are using this to output our book data
    # Using self method to refer the data in the class itself
    def __str__(self):
        return f"{self.title}; Rating:({self.rating})"
