
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout


# REGISTER PAGE
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# CLIENT LOGIN
def user_login(request):

    error = None

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and not user.is_staff:
            login(request, user)
            return redirect('home')

        else:
            error = 'Invalid Client Username or Password.'

    return render(
        request,
        'accounts/login.html',
        {'error': error}
    )


# CLIENT LOGOUT
def user_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('login')


# ADMIN LOGIN
def admin_login(request):

    error = None

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:

            login(request, user)
            return redirect('dashboard')

        else:
            error = 'Invalid Admin Username or Password.'

    return render(
        request,
        'accounts/admin_login.html',
        {'error': error}
    )


# ADMIN LOGOUT
def admin_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('admin_login')
