from django.urls import path, include
from .views import (
    ListCreateCompany,
    RetrieveCompany
)


urlpatterns = [
    path("companies/", ListCreateCompany.as_view(), name="list-create-company"),
    path("companies/<int:pk>/", RetrieveCompany.as_view(), name="retrieve-company"),
]