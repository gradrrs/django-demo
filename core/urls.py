from django.urls import path, include
from django.contrib import admin
from users.views import login_view  

urlpatterns = [
    path('', login_view, name='home'),      
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),  
]