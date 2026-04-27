from django.shortcuts import render, redirect
from .forms import UserRegistrationForm, BookForm, LoginForm
from django.contrib.auth.models import User
from django.contrib.auth import  login as auth_login
from django.contrib.auth import logout
from django.contrib import messages
from .models import Borrow , Book 
from datetime import date


def register(request):
    form=UserRegistrationForm()
    if request.method=='POST':
        form=UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False) #don't save yet
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login') # After successful registration, redirect the user to the login page.
    return render(request, 'register.html', {'form': form})

def login(request):
    form=LoginForm()
    if request.method=='POST':
        form=LoginForm(request.POST)
        if form.is_valid():
            try:
                user=User.objects.get(username=request.POST['username'])
                
                if user.check_password(request.POST['password']):
                    auth_login(request, user) # in short, this line logs the user in by creating a session for them. 
                    return redirect('home') 
                else:
                    messages.error(request, 'Invalid password')
            except User.DoesNotExist:
                messages.error(request, 'User does not exist')
                return redirect('register')

    
    return render(request, 'login.html', {'form': form}) 
        
def upload_book(request):
    form=BookForm()
    if request.method=='POST':
        form=BookForm(request.POST, request.FILES) # request.POST carries only text data, while request.FILES carries the image data since we have an ImageField in our Book model. 
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request, 'upload_book.html', {'form': form})

def borrow_book(request,id):
    book=Book.objects.get(id=id)
    Borrow.objects.create(book=book,borrower=request.user)
    messages.success(request, f'You borrowed "{book.title}"! Return within 5 days.')
    return redirect('home')

def return_book(request,id):
    borrow=Borrow.objects.get(id=id)
    borrow.returned=True
    borrow.return_date=date.today()
    if borrow.return_date > borrow.due_date:
        borrow.book.price=borrow.book.price+borrow.book.price*0.20
        messages.warning(request, f'Returned late! Total: {borrow.book.price}')
    else:
       messages.success(request, f'Book returned on time' )
    borrow.save()
    return redirect('home')


def logout_view(request):
    logout(request)
    return redirect('login')
    
def home(request):
    books = Book.objects.all()   
    return render(request, 'home.html', {'books': books})
