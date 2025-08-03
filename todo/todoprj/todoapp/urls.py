from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home-page'),
    path('register/', views.register, name='register'),
    path('login/', views.loginpage, name='login'),
    path('logout/', views.logout_view, name='logout'),  # Use your custom logout view

    # Task operations
    path('delete/<int:id>/', views.delete_todo, name='delete'),
    path('update/<int:id>/', views.update_todo, name='update'),
    path('profile/', views.profile_view, name='profile'),
]





