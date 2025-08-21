from django.urls import path, include
from .views import (
    ListReview,
)


urlpatterns = [
    path("companies/<int:pk>/reviews/", ListReview.as_view(), name="list-review"),
]