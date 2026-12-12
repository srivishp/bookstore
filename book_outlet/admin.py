from django.contrib import admin
# > Without registering your models in this admin.py file, you cannot see its related fields and data in the dashboard.
# You can still access them via the shell though
from .models import Book, Author, Address, Country

# Register your models here.
"""
* AI EXPLANATION
slugify() is imported in the model, but the only code that calls it is currently commented out. So the model does not automatically generate a slug when a Book is saved.

The admin handles a separate case: admin.py configures prepopulated_fields to fill the slug from the title while entering a book in the admin. That’s a form convenience, not a model-level guarantee—other code can still create a Book with an empty slug.

Finally, get_absolute_url() passes the slug to the book-detail route in urls.py.
"""


class BookAdmin(admin.ModelAdmin):
    # > WE CAN USE THIS CLASS TO MODIFY ADMIN DASH SETTINGS WITHOUT CLUTTERING THE MODELS.PY FILE
    # add , to make it a tuple (or else it would be just a string)
    # slugTuple = ("slug",)
    prepopulateTitle = ("title",)

    # * Making the slug a pre-populated read only field
    # # For prepopulated_fields to work we need to remove it as readonly_fields (readonly can't be edited)
    # % WE NEED TO CONSIDER THE USER'S PREFERENCE TO CHANGE THE SLUG IN CASE IT IS NOT LIKEABLE. SO FOR NOW IT WILL BE EDITABLE
    # readonly_fields = slugTuple
    # Django can understand that this is a SlugField in models.py and calls slugify under the hood and displays it correctly
    prepopulated_fields = {"slug": prepopulateTitle}

    list_filter = ("author", "rating",)
    list_display = ("title", "author",)


# % Create an admin super user by running python manage.py createsuperuser
# > Then register the Book model here
admin.site.register(Book, BookAdmin)
admin.site.register(Author)
admin.site.register(Address)
admin.site.register(Country)
