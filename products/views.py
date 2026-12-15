from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework import status

from rest_framework .generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

from rest_framework.permissions import IsAuthenticated

from .models import Product
from .serializers import ProductSerializer


class GenericsListCreateAPIView(ListCreateAPIView):

    querryset = Product.objects.all()

    serializer_class = ProductSerializer

    permission_classes = [IsAuthenticated]

class GenericsRetrieveUpdateAPIView(RetrieveUpdateDestroyAPIView):

    querryset = Product.objects.all()

    serializer_class = ProductSerializer

    permission_classes = [IsAuthenticated]
