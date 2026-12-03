from django.urls import path
from . import views

urlpatterns = [
    path('lookups/', views.lookup_examples, name='lookup_examples'),
]
