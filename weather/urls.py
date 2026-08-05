from django.urls import path  # type: ignore[import]  # noqa: I001
from . import views

urlpatterns = [
    path('', views.index),
]
