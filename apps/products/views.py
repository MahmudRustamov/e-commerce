from itertools import product

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.products.models import Product
from apps.products.serializers import ProductModelSerializer


class ProductCreateAPIView(APIView):
    serializer_class = ProductModelSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)
        else:
            return Response(data=serializer.errors)


    def get(self, request):
        products = Product.objects.all()
        serializer = self.serializer_class(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class ProductDetailAPIView(APIView):
    model = Product

    def get_object(self, request, pk):
        try:
            product = self.model.objects.filter(pk=pk)
        except Product.DoesNotExist:
            return Response({'message':'Not found'})



    def put(self, request, pk):
        pass



