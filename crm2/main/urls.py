from django.urls import path
from . import views

urlpatterns = [
    path('clients/', views.clients_page, name='clients_page'),
    path('api/clients/', views.clients_api, name='clients_api'),
    path('api/clients/add/', views.client_add, name='client_add'),
    path('api/clients/<int:pk>/', views.client_update, name='client_update'),
    path('api/clients/<int:pk>/delete/', views.client_delete, name='client_delete'),
]
