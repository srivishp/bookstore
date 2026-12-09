from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.

# % If the structure/schema of the model(title, rating etc...) is changed then we have to run makemigrations & migrate again in the terminal


class Book(models.Model):
    #! Everytime a new field is added to the DB, we must do makemigrations & migrate in the shell or else the DB and code won't sync
    # Check django docs for the below Fields
    # ? Django will automatically pluralize and create a Books table
    # It will also create an id field automatically, that field will automatically have a db_index. We are using the id as a primary key, although we can set primaryKey = true for other fields
    title = models.CharField(max_length=80)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])
    # null = True says this value can be null. If you don't set it, Django will ask you.
    # blank = True allows the field to be empty
    author = models.CharField(blank=True, max_length=30)
    isBestSelling = models.BooleanField(default=False)
    # Adding a slug field
    # shows /the-hobbit in the url instead of /0 or something. Keeps it elegant for viewers and for search engines
    # % For the fields that are most used, like the slug, which is used every time someone opens a book, we acan improve the performance by using db_index
    # db_index tells django that this is an index of a database, so the performance is improved
    # ? Creating an index itself decreases performance so we should use it only for the most frequently used items
    # > blank also takes admin the user dashboard into consideration (as the field is required there, but we are programatically setting a slug here)
    # > Setting editable= False tells Django that this field should not be editable in the admin Dashboard (so the field won't even show up in the dash)
    # We need both blank = True & editable = False for this field
    # ? But we may want to see the pre-populated slug url as we type the title, so there are other ways to do that in the admin.py file
    slug = models.SlugField(default="", blank=True, null=False, db_index=True)

    # > get_absolute_url() is a model method that returns the canonical URL path for a specific model instance.
    # # It keeps your links consistent across templates, views, and the Django admin instead of hardcoding paths everywhere.

    def get_absolute_url(self):
        # Using get_absolute_url & reverse funtion to build the URL for the details page using the id(later we have changed the id to slug)
        # * Here, this method, the reverse function and the id of the book are all provided by django
        return reverse("book-detail", args=[self.slug])

    # % Overriding the built-in save() method
    # ? Also, forwarding extra arguments (args & keyword args)

    # % WE NEED TO REMOVE THIS BLOCK ENTIRELY BECAUSE ADMIN FILE HANDLES SLUGFIELD AUTOMATICALLY
    # def save(self, *args, **kwargs):
    #     # Using the built in slugify method to transform strings to slugs
    #     self.slug = slugify(self.title)
    #     # the super() & arguments ensure Django's built-in functionality of the save() method still works
    #     super().save(*args, **kwargs)

    # > This method exists on every class in Python which we are overriding
    # We are using this to output our book data
    # Using self method to refer the data in the class itself

    def __str__(self):
        return f"{self.title}; Rating:({self.rating})"
