from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('travel/', include('travel.urls')),
    path('bookings/', include('bookings.urls')),
    path('', RedirectView.as_view(url='/travel/', permanent=False)),
]
