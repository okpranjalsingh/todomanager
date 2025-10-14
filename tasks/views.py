from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .models import Task
from .serializers import (
    TaskSerializer,
    UserSerializer,

)
from django.contrib.auth.models import User
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django_filters.rest_framework import DjangoFilterBackend



class RegisterUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends=[DjangoFilterBackend]
    filterset_fields=['completed']

    def get_queryset(self):
        return Task.objects.filter(owner= self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)


class TaskRetriveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(owner = self.request.user)

class Debug:
    pass