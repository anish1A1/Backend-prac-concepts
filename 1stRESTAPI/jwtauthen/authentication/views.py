from rest_framework import status
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView
from django.contrib.auth import get_user_model
from .serializers import *

User = get_user_model()
class HomeView(APIView):
    permission_classes = [AllowAny]
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return super().get_permissions()
    
    def get(self, request):
        return Response (
            { 
                'message' : 'This is a welcome Page.',
            },
            status=status.HTTP_200_OK,
            )
    
    def post(self, request):
        return Response({
            "message": "Post Successfully got",
            "user" : str(request.user),
            "data" : request.data
        }, status=status.HTTP_201_CREATED,)


class RegisterView(CreateAPIView):
    model = User
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny,]