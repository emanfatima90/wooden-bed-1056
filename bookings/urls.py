from django.urls import path
from . import views

urlpatterns = [
    path('', views.booking_list, name='list'),
    path('add/', views.booking_create, name='add'),
    path('edit/<int:id>/', views.booking_update, name='edit'),
    path('delete/<int:id>/', views.booking_delete, name='delete'),
]