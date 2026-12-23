from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


# Website Entry
def home_entry(request):

    if request.user.is_authenticated:
        return redirect('home')

    return redirect('login')


# Home Page
@login_required(login_url='login')
def home(request):
    return render(request, 'home.html')