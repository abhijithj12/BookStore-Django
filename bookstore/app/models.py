from django.db import models
from django.contrib.auth.models import User
from datetime import date, timedelta

#User model is already provided by Django's built-in authentication system, so we can use that directly for user registration and login.
# In simple words, we can use the User model to handle user accounts without needing to create a separate model for it. 

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    cover_image = models.ImageField(upload_to='book_covers/')


def due_date():    
    return date.today() + timedelta(days=7) # This function calculates the due date for a borrowed book by adding 14 days to the current date. When a book is borrowed, this function will be called to set the due date for returning the book.

class Borrow(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE) # on_delete=models.CASCADE means that if a book is deleted, all related borrow records will also be deleted.
    borrower = models.ForeignKey(User, on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True) # auto_now_add=True means when a person borrows a book, the current date will be automatically recorded as the borrow date.
    due_date = models.DateField(default=due_date) # default=due_date means that the due date will be automatically calculated using the due_date function.
    returned=models.BooleanField(default=False)
    return_date = models.DateField(null=True, blank=True) # null=True means that this field can be empty, and blank=True means that the field can be left blank in forms.