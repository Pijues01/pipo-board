from django.shortcuts import render , redirect

# Create your views here.
def dashboard(request):
    return render(request, 'dashboard.html')

def mynotes(request):
    return render(request, 'mynotes.html')

def publicnotes(request):
    return render(request, 'publicnotes.html')

def addnote(request):
    return render(request, 'addnote.html')

def pinned(request):
    return render(request, 'pinned.html')

def archive(request):
    return render(request, 'archive.html')

def trash(request):
    return render(request, 'trash.html')

def profile(request):
    return render(request, 'profile.html')
