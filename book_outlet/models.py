from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.
# ! Everytime a new field is added to the DB, the structure/schema of the model(title, author, rating etc...) is changed.
# ! So, we have to run makemigrations & migrate in the shell or else the DB and code won't sync


# Creating a Country class to show Many-to-Many relationship
class Country(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=3)

    class Meta:
        verbose_name_plural = "Countries"

    def __str__(self):
        return f"{self.name} ({self.code})"


# Creating an Address class to show One-to-One relationship
class Address(models.Model):
    street = models.CharField(max_length=80)
    pin_code = models.CharField(max_length=6)
    city = models.CharField(max_length=80)
    country = models.CharField(max_length=80)

    def __str__(self):
        return f"{self.street} {self.city} {self.country} {self.pin_code}"

    """
    Meta class is an optional inner class within a model used to define model metadata—anything that is not a database field.
    It configures how Django interacts with the database, handles queries, and displays the model in the admin panel.
    """
    # # Here we are using the Meta class to display the Addresses properly in the left column in the admin panel
    class Meta:
        verbose_name_plural = "Addresses List"


# We are creating another class for Author
# Stores Author data with a One-to-Many relationship with books.
class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    # ? using related_name won't have a _set for one to one relations
    # so here it will just be author, in this address field
    address = models.OneToOneField(
        Address, on_delete=models.CASCADE, null=True)

    def full_name(self):
        # This method below will display the names properly or else it just shows Author (object) instead of names
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name()


class Book(models.Model):

    # -------------------------------------------------------------------------------------
    # Check django docs for the below Fields (CharField, IntegerField etc)
    # ? Django will automatically pluralize and create a Books table
    # It will also create an id field automatically, that field will automatically have a db_index. We are using the id as a primary key, although we can set primaryKey = true for other fields
    # -------------------------------------------------------------------------------------

    title = models.CharField(max_length=80)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])

    # -------------------------------------------------------------------------------------
    # >  We are setting author to be a foreign key
    # # Value inserted here is a pointer at an entry in the Author table.
    # % This is a one to many relationship. One author can have many books, but a book can only have one author.
    # Here, on_delete handles deletions of an author.
    # If an author is deleted, we can either delete all their books or set the author to null. We will set it to CASCADE.
    # ? related_name tells django what class we are relating Author to. If nothing is set Django by default does "book_set"
    # ? Takes lowercase of class name and appends _set to it. In the shell we can do, jrr.books and we get list of books by jrr tolkien
    # Of course we need to set jrr = Author.objects.get(...) before we run this
    # * null = True says this value can be null. If you don't set it, Django will ask you.
    # * blank = True allows the field to be empty
    # -------------------------------------------------------------------------------------

    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, null=True, related_name="books")
    isBestSelling = models.BooleanField(default=False)

    # -------------------------------------------------------------------------------------
    # Adding a slug field
    # shows /the-hobbit in the url instead of /0 or something. Keeps it elegant for viewers and for search engines
    # % For the fields that are most used, like the slug, which is used every time someone opens a book, we acan improve the performance by using db_index
    # db_index tells django that this is an index of a database, so the performance is improved
    # ? Creating an index itself decreases performance so we should use it only for the most frequently used items
    # > blank also takes admin the user dashboard into consideration (as the field is required there, but we are programatically setting a slug here)
    # > Setting editable= False tells Django that this field should not be editable in the admin Dashboard (so the field won't even show up in the dash)
    # We need both blank = True & editable = False for this field
    # ? But we may want to see the pre-populated slug url as we type the title, so there are other ways to do that in the admin.py file
    # -------------------------------------------------------------------------------------

    slug = models.SlugField(default="", blank=True, null=False, db_index=True)

    # -------------------------------------------------------------------------------------
    # > Django automatically handles the mapping behind the scene, for Many-to-many fields
    # So that multiple countries can have multiple books published & a book can be published in many countries
    # % We don't even need on_delete for this, because it is handled automatically
    # -------------------------------------------------------------------------------------
    published_countries = models.ManyToManyField(Country, null=False)

    # -------------------------------------------------------------------------------------
    # > get_absolute_url() is a model method that returns the canonical URL path for a specific model instance.
    # # It keeps your links consistent across templates, views, and the Django admin instead of hardcoding paths everywhere.
    # Using get_absolute_url & reverse funtion to build the URL for the details page using the id(later we have changed the id to slug)
    # -------------------------------------------------------------------------------------

    def get_absolute_url(self):

        return reverse("book-detail", args=[self.slug])

    def __str__(self):
        return f"{self.title}"

    # ------------------COMMENTS FOR A REMOVED BLOCK OF CODE-------------------------------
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
    # -------------------------------------------------------------------------------------
