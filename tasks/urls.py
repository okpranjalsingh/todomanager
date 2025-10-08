from django.urls import path
from .views import RegisterUserView, TaskListCreateView, TaskRetriveUpdateDeleteView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



urlpatterns = [
    path('register/', RegisterUserView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name = 'TokenObtainPairView.as_view'),
    path('token/refresh', TokenRefreshView.as_view(), name = 'TokenObtainPairView'),
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRetriveUpdateDeleteView.as_view(), name='task-rud'),
]
