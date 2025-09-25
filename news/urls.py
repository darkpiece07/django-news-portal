from django.urls import path
from .views import NewsListCreateAPIView, NewsDetailAPIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/news/', NewsListCreateAPIView.as_view(), name='news_list_create'),
    path('api/news/<int:pk>/', NewsDetailAPIView.as_view(), name='news_detail'),
]
