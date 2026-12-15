from django.urls import path

from .views import GenericsListCreateAPIView,GenericsRetrieveUpdateAPIView

from rest_framework.permissions import obtain_auth_token

urlpatterns = [
    path('product/',GenericsListCreateAPIView.as_view()),
    path('product/<int:pk>/',GenericsRetrieveUpdateAPIView.as_view()),
    path('api/token/', obtain_auth_token),
]

