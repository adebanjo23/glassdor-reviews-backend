import datetime

from rest_framework import serializers
from django.utils.translation import gettext_lazy as _

from .models import Company


class CompanySerializer:
    class Create(serializers.ModelSerializer):
        class Meta:
            model = Company
            fields = ["name", "search_query"]
    

    class Retrieve(serializers.ModelSerializer):
        class Meta:
            model = Company
            fields = "__all__"