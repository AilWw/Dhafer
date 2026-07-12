from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('news/', views.news, name='news'),
    path('jobs/', views.jobs, name='jobs'),
    path('contact/', views.contact, name='contact'),
]
