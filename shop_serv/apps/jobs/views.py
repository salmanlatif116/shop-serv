from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import JobModel, User
from .serializers import JobSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated

class JobsViewSet(ModelViewSet):
    queryset = JobModel.objects.all()
    serializer_class = JobSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    lookup_field = "id"

    def get_queryset(self):
        user = self.request.user
        if user.role == "Technician":
            return JobModel.objects.all()
        else:
            return JobModel.objects.filter(user=self.request.user)