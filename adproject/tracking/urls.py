from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tracking/', views.tracking_list, name='tracking_list'),
    path('add/', views.add_tracking, name='add_tracking'),
]