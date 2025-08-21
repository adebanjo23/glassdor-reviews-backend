import datetime

from rest_framework import serializers
from django.utils.translation import gettext_lazy as _

from .models import Review
 

class ReviewSerializer(serializers.ModelSerializer):
        class Meta:
            model = Review
            fields = "__all__"