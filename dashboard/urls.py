from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create_ticket/', views.create_ticket, name='create_ticket'),
    path('tickets/', views.ticket_list, name='tickets')
]