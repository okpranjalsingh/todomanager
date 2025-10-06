from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id','owner','title', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id','owner', 'created_at', 'updated_at']
        

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password':{'write_only': True}}

    def create(self, validate_data):
        user = User(username=validate_data['username'])
        user.set_password(validate_data['password'])

        user.save()
        return user
