from django.utils import timezone

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from subscriptions.models import Subscription
from .models import Category, Product, File
from .serializers import CategorySerializer, ProductSerializer, FileSerializer


class CategoryListView(APIView):

    def get(self, request):
        categories = Category.objects.filter(is_enable=True)
        serializer = CategorySerializer(categories, many=True, context={'request': request})
        return Response(serializer.data)


class CategoryDetailView(APIView):

    def get(self, request, pk):
        try:
            category = Category.objects.get(pk=pk, is_enable=True)
        except Category.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CategorySerializer(category, context={'request': request})
        return Response(serializer.data)


class ProductListView(APIView):

    def get(self, request):
        products = Product.objects.filter(is_enable=True).prefetch_related('categories')
        serializer = ProductSerializer(products, many=True, context={'request': request})
        return Response(serializer.data)


class ProductDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        if not Subscription.objects.filter(
            user=request.user,
            expire_time__gt=timezone.now()
        ).exists():
            return Response(status=status.HTTP_401_UNAUTHORIZED)

        try:
            product = Product.objects.get(pk=pk, is_enable=True)
        except Product.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = ProductSerializer(product, context={'request': request})
        return Response(serializer.data)


class FileListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, product_id):
        if not Subscription.objects.filter(user=request.user, expire_time__gt=timezone.now()).exists():
            return Response({'detail': 'An active subscription is required.'}, status=status.HTTP_403_FORBIDDEN)
        files = File.objects.filter(product_id=product_id, is_enable=True)
        serializer = FileSerializer(files, many=True, context={'request': request})
        return Response(serializer.data)


class FileDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, product_id, pk):
        if not Subscription.objects.filter(user=request.user, expire_time__gt=timezone.now()).exists():
            return Response({'detail': 'An active subscription is required.'}, status=status.HTTP_403_FORBIDDEN)
        try:
            file = File.objects.get(pk=pk, product_id=product_id, is_enable=True)
        except File.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = FileSerializer(file, context={'request': request})
        return Response(serializer.data)
