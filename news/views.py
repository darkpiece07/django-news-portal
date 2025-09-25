from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
from .models import News
from .serializers import NewsSerializer
from .permissions import NewsPermission

class NewsListCreateAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        news = News.objects.all()
        serializer = NewsSerializer(news, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_authenticated or request.user.role not in ['reporter','editor','admin']:
            return Response({'detail':'Not allowed'}, status=status.HTTP_403_FORBIDDEN)
        serializer = NewsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NewsDetailAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly, NewsPermission]

    def get_object(self, pk, request):
        news = get_object_or_404(News, pk=pk)
        self.check_object_permissions(request, news)
        return news

    def get(self, request, pk):
        news = self.get_object(pk, request)
        serializer = NewsSerializer(news)
        return Response(serializer.data)

    def put(self, request, pk):
        news = self.get_object(pk, request)
        serializer = NewsSerializer(news, data=request.data)
        if serializer.is_valid():
            serializer.save(author=news.author)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        news = self.get_object(pk, request)
        serializer = NewsSerializer(news, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(author=news.author)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        news = self.get_object(pk, request)
        news.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
