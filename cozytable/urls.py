from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('dashboard/', include('dashboard.urls')),

    path('admin/', admin.site.urls),

    path('accounts/', include('accounts.urls')),
    
    path('menu/', include('menu.urls')),
    
    path('', include('core.urls')),
]