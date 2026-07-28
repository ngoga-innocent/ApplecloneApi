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
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from .models import GeneratedLink
from .serializers import GeneratedLinkSerializer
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
    # print("fetching user called")
    queryset = UserCredentials.objects.all()
    # print("returned data",queryset.values())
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




import logging

from django.db import IntegrityError
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework import filters, status
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import GeneratedLink
from .serializers import GeneratedLinkSerializer


logger = logging.getLogger(__name__)


class GeneratedLinkViewSet(ModelViewSet):
    serializer_class = GeneratedLinkSerializer
    queryset = GeneratedLink.objects.all()
    lookup_field = "slug"

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "is_active",
    ]

    search_fields = [
        "title",
        "slug",
    ]

    ordering_fields = [
        "title",
        "created_at",
        "updated_at",
    ]

    ordering = ["-created_at"]

    def list(self, request, *args, **kwargs):
        try:
            return super().list(request, *args, **kwargs)

        except Exception:
            logger.exception("Failed to fetch generated links.")

            return Response(
                {
                    "success": False,
                    "message": "Unable to fetch generated links.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def retrieve(self, request, *args, **kwargs):
        try:
            return super().retrieve(request, *args, **kwargs)

        except GeneratedLink.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Generated link not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception:
            logger.exception("Failed to retrieve generated link.")

            return Response(
                {
                    "success": False,
                    "message": "An unexpected error occurred.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        try:
            serializer.is_valid(raise_exception=True)
            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Link generated successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )

        except IntegrityError:
            return Response(
                {
                    "success": False,
                    "message": "A link with this slug already exists.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception:
            logger.exception("Failed to create generated link.")

            return Response(
                {
                    "success": False,
                    "message": "Unable to create generated link.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)

        try:
            instance = self.get_object()

            serializer = self.get_serializer(
                instance,
                data=request.data,
                partial=partial,
            )

            serializer.is_valid(raise_exception=True)
            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Generated link updated successfully.",
                    "data": serializer.data,
                }
            )

        except GeneratedLink.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Generated link not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except IntegrityError:
            return Response(
                {
                    "success": False,
                    "message": "Slug already exists.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception:
            logger.exception("Failed to update generated link.")

            return Response(
                {
                    "success": False,
                    "message": "Unable to update generated link.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def partial_update(self, request, *args, **kwargs):
        kwargs["partial"] = True
        return self.update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            instance.delete()

            return Response(
                {
                    "success": True,
                    "message": "Generated link deleted successfully.",
                },
                status=status.HTTP_200_OK,
            )

        except GeneratedLink.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Generated link not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception:
            logger.exception("Failed to delete generated link.")

            return Response(
                {
                    "success": False,
                    "message": "Unable to delete generated link.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    @action(
    detail=True,
    methods=["get"],
    permission_classes=[],
    url_path="public"
    )
    def public(self, request, slug=None):

        try:

            link = self.get_object()

            if not link.is_active:
                return Response(
                    {
                        "success": False,
                        "message": "This link is inactive."
                    },
                    status=status.HTTP_404_NOT_FOUND
                )


            serializer = self.get_serializer(link)


            return Response(
                {
                    "success": True,
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )


        except GeneratedLink.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Device link not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )


        except Exception:

            logger.exception(
                "Failed to retrieve public device link."
            )

            return Response(
                {
                    "success": False,
                    "message": "Something went wrong."
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )