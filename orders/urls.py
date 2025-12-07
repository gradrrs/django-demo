from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='order_list'),          
    path('admin/', views.order_admin, name='order_admin'),  
]