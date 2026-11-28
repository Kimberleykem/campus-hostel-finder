from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('hostel_list')),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('hostels/', include('hostels.urls')),
]