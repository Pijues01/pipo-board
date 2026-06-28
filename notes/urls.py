from notes import views
from django.urls import path

urlpatterns = [
    path('dashboard', views.dashboard, name='dashboard'),
    path('mynotes', views.mynotes, name='mynotes'),
    path('publicnotes', views.publicnotes, name='publicnotes'),
    path('addnote', views.addnote, name='addnote'),
    path('pinned', views.pinned, name='pinned'),
    path('archive', views.archive, name='archive'),
    path('trash', views.trash, name='trash'),
    path('profile', views.profile, name='profile'),
]