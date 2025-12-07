from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='products_guest'),           
    path('filtered/', views.product_list_filtered, name='products_filtered'), 
]