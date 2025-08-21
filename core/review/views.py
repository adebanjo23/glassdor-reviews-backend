from rest_framework import status, decorators, response, views
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer
from rest_framework.pagination import LimitOffsetPagination

from loguru import logger
from drf_spectacular.utils import extend_schema


from .models import Review
from .serializers import ReviewSerializer
from core.utils import exceptions


@extend_schema(tags=["Review"])
class ListReview(views.APIView):
    http_method_names = ["get", ]
    permission_classes = []
    renderer_classes = [JSONRenderer, ]
    pagination_class = LimitOffsetPagination


    def get_paginator(self):
        if not hasattr(self, "_paginator"):
            self._paginator = self.pagination_class()
            self._paginator.default_limit = 50
        return self._paginator
    

    def paginate_queryset(self, queryset):
        paginator = self.get_paginator()
        return paginator.paginate_queryset(queryset, self.request, view=self)


    def get_paginated_response(self, data):
        paginator = self.get_paginator()
        return paginator.get_paginated_response(data)
    
    
    @extend_schema(
        description="endpoint to get all monitored companies",
        request=None,
        responses={200: ReviewSerializer(many=True)},
    )
    def get(self, request, pk):
        reviews = Review.objects.filter(company__id=pk)
        page = self.paginate_queryset(reviews)
        
        if page is not None:         
            serializer = ReviewSerializer(page, many=True) 
            return self.get_paginated_response(serializer.data)

        serializer = ReviewSerializer(reviews, many=True)
        return response.Response(serializer.data, status=status.HTTP_200_OK)
    
