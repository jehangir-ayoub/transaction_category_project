from django.urls import path
from .views import CategorizeView

urlpatterns = [
    path('categorize/', CategorizeView.as_view()),
]