from django.urls import path, include
from django.contrib import admin
from users.views import login_view, logout_view, guest_products

urlpatterns = [
    path('', login_view, name='home'),                    
    path('admin/', admin.site.urls),                        
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('guest/', guest_products, name='guest_products'),  
    
    path('products/', include('products.urls')),           
    path('orders/', include('orders.urls')),                
]