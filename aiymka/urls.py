from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),               
    path('about/', views.about, name='about'),         
    path('projects/', views.projects, name='projects'), 
    path('projects/<int:photo_id>/', views.photo_detail, name='photo_detail'),
    path('info/', views.info, name='info'),
]