from rest_framework import status, decorators, response, views
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer
from rest_framework.pagination import LimitOffsetPagination

from loguru import logger
from drf_spectacular.utils import extend_schema


from .models import Company
from .serializers import CompanySerializer
from core.utils import exceptions


@extend_schema(tags=["Company"])
class ListCreateCompany(views.APIView):
    http_method_names = ["get", "post"]
    permission_classes = []
    parser_classes = [JSONParser, ]
    renderer_classes = [JSONRenderer, ]
    pagination_class = LimitOffsetPagination

    def get_paginator(self):
        if not hasattr(self, "_paginator"):
            self._paginator = self.pagination_class()
            self._paginator.default_limit = 10
        return self._paginator
    

    def paginate_queryset(self, queryset):
        paginator = self.get_paginator()
        return paginator.paginate_queryset(queryset, self.request, view=self)


    def get_paginated_response(self, data):
        paginator = self.get_paginator()
        return paginator.get_paginated_response(data)
    

    @extend_schema(
        description="endpoint to add a  company for monitoring",
        request=CompanySerializer.Create,
        responses={201: CompanySerializer.Retrieve},
    )
    def post(self, request):
        serializer = CompanySerializer.Create(data=request.data)
        serializer.is_valid(raise_exception=True)
        company = serializer.save()
        return response.Response(
            CompanySerializer.Retrieve(company).data, status=status.HTTP_201_CREATED
        )
    
    @extend_schema(
        description="endpoint to get all monitored companies",
        request=None,
        responses={200: CompanySerializer.Retrieve(many=True)},
    )
    def get(self, request):
        companies = Company.objects.all()
        page = self.paginate_queryset(companies)
        
        if page is not None:         
            serializer = CompanySerializer.Retrieve(page, many=True) 
            return self.get_paginated_response(serializer.data)

        serializer = CompanySerializer.Retrieve(companies, many=True)
        return response.Response(serializer.data, status=status.HTTP_200_OK)
    

@extend_schema(tags=["Company"])
class RetrieveCompany(views.APIView):
    http_method_names = ["get", ]
    permission_classes = []
    renderer_classes = [JSONRenderer, ]


    @extend_schema(
        description="endpoint to get a company by id",
        request=None,
        responses={200: CompanySerializer.Retrieve},
    )
    def get(self, request, pk):
        try:
            company = Company.objects.get(pk=pk)
        except Company.DoesNotExist:
            raise exceptions.CustomException(
                status_code=status.HTTP_404_NOT_FOUND,
                message="Company not found"
            )
        
        serializer = CompanySerializer.Retrieve(company)
        return response.Response(serializer.data, status=status.HTTP_200_OK)
