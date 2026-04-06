from rest_framework import serializers
from django.contrib.auth.models import User
from .models import ProfessionalProfile, Client, Project, Assignment

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class ProfessionalProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfessionalProfile
        fields = '__all__'

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = '__all__'

class AssignmentSerializer(serializers.ModelSerializer):
    # Esto permite ver el nombre del colaborador en lugar de solo el ID
    collaborator_detail = UserSerializer(source='collaborator', read_only=True)
    
    class Meta:
        model = Assignment
        fields = ['id', 'project', 'collaborator', 'collaborator_detail', 'role', 'assigned_hours', 'assigned_at']

class ProjectSerializer(serializers.ModelSerializer):
    # Muestra los detalles del cliente y los colaboradores asignados
    client_name = serializers.ReadOnlyField(source='client.name')
    assignments = AssignmentSerializer(source='assignment_set', many=True, read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'name', 'client', 'client_name', 'start_date', 'end_date', 'assignments']