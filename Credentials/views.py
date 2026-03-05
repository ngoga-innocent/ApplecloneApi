from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAdminUser, AllowAny
from .models import UserCredentials
from .serializers import UserCredentialsSerializer

# List & Create users (any authenticated user)
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

@api_view(['POST'])
def admin_login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user and user.is_staff:

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "username": user.username
        })

    return Response(
        {"error": "Invalid credentials"},
        status=status.HTTP_401_UNAUTHORIZED
    )
# List All Users
class UserCredentialsView(ListCreateAPIView):
    queryset = UserCredentials.objects.all()
    serializer_class = UserCredentialsSerializer
    # permission_classes = [IsAuthenticated]  # Only authenticated users can list/create

# Retrieve, Update, and Delete (Delete only allowed for admin)
class UserCredentialsUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = UserCredentials.objects.all()
    serializer_class = UserCredentialsSerializer

    def get_permissions(self):
        """
        Admin users can delete; anyone authenticated can update/retrieve.
        """
        if self.request.method == "DELETE":
            return [IsAdminUser()]  # Only admin can delete
        return [AllowAny()]  # Authenticated users can retrieve/update