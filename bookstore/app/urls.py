from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),      
    path('logout/', views.logout_view, name='logout'),           
    path('upload_book/', views.upload_book, name='upload_book'),
    path('borrow_book/<int:id>/', views.borrow_book, name='borrow_book'),   
    path('return_book/<int:id>/', views.return_book, name='return_book'),
]