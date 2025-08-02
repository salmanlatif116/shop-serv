from django.urls import path
from .views import Testing

urlpatterns = [
    
    path("users/", view=Testing.as_view())
]
