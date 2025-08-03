from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import todo, UserProfile
from .forms import UserProfileForm
from datetime import datetime, date


# ✅ Home Page - Todo Dashboard
@login_required(login_url='login')
def home(request):
    if request.method == 'POST':
        task = request.POST.get('task')
        due_date_input = request.POST.get('due_date')

        due_date = None
        if due_date_input:
            try:
                due_date = datetime.strptime(due_date_input, '%Y-%m-%d').date()
            except ValueError:
                messages.error(request, 'Invalid date format.')

        if task:
            todo.objects.create(user=request.user, name=task, due_date=due_date)

    todos = todo.objects.filter(user=request.user).order_by('due_date', 'status')
    return render(request, 'todoapp/todo.html', {
        'todos': todos,
        'today': date.today()
    })


# ✅ User Registration
def register(request):
    if request.user.is_authenticated:
        return redirect('home-page')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if len(password) < 3:
            messages.error(request, 'Password must be at least 3 characters long.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already in use.')
            return redirect('register')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'todoapp/register.html')


# ✅ Login
def loginpage(request):
    if request.user.is_authenticated:
        return redirect('home-page')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home-page')
        else:
            messages.error(request, 'Incorrect username or password.')
            return redirect('login')

    return render(request, 'todoapp/login.html')


# ✅ Logout
@login_required(login_url='login')
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login')


# ✅ Delete Task
@login_required(login_url='login')
def delete_todo(request, id):
    try:
        task = todo.objects.get(id=id, user=request.user)
        task.delete()
        messages.success(request, 'Task deleted successfully.')
    except todo.DoesNotExist:
        messages.error(request, 'Task not found or you do not have permission to delete it.')
    return redirect('home-page')


# ✅ Mark Task as Completed
@login_required(login_url='login')
def update_todo(request, id):
    try:
        task = todo.objects.get(id=id, user=request.user)
        task.status = True
        task.save()
        messages.success(request, 'Task marked as completed.')
    except todo.DoesNotExist:
        messages.error(request, 'Task not found or you do not have permission.')
    return redirect('home-page')


# ✅ User Profile View
@login_required(login_url='login')
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'todoapp/profile.html', {
        'form': form,
        'profile': profile
    })






