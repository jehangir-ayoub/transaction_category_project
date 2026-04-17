from django.urls import path, include

urlpatterns = [
    path('api/', include('api.urls')),
]


# =========================
# api/urls.py
# =========================
from django.urls import path, include

urlpatterns = [
    path('api/', include('api.urls')),
]