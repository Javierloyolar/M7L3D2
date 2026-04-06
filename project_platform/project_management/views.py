from rest_framework import viewsets
from .models import ProfessionalProfile, Client, Project, Assignment
from .serializers import (
    ProfessionalProfileSerializer, 
    ClientSerializer, 
    ProjectSerializer, 
    AssignmentSerializer
)

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    # Optimizamos con select_related para que la API sea veloz
    queryset = Project.objects.all().select_related('client')
    serializer_class = ProjectSerializer

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

class ProfessionalProfileViewSet(viewsets.ModelViewSet):
    queryset = ProfessionalProfile.objects.all()
    serializer_class = ProfessionalProfileSerializer