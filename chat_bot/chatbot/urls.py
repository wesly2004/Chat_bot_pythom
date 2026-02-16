from django.urls import path
from . import views

urlpatterns = [
    path("", views.chat, name="chat"),   # /
    path("ia/", views.ia, name="ia"),    # /ia/
]
