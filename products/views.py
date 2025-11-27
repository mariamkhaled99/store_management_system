from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import DjangoModelPermissions
from .serializers import ProductSerializer
from rest_framework.exceptions import PermissionDenied

# Create your views here.


class ProductCreateView(generics.CreateAPIView):
    serializer_class = ProductSerializer
    # ? should default to IsAuthenticated from settings.py
    # permission_classes = [DjangoModelPermissions]

    def perform_create(self, serializer):
        user = self.request.user

        # ? one of them should be enough
        # Must be employee
        if user.role != "employee":
            raise PermissionDenied("Only employees can create products.")

        # Must have Django add permission (from group)
        if not user.has_perm("products.add_product"):
            raise PermissionDenied("You do not have permission to add products.")

        # If all checks pass
        serializer.save(added_by=user)
        
class ProductListView(generics.ListAPIView):
    serializer_class = ProductSerializer
    # ? should default to IsAuthenticated from settings.py
    # permission_classes = [DjangoModelPermissions]

    def perform_create(self, serializer):
        user = self.request.user

        # ? one of them should be enough
        # Must be employee
        if user.role != "employee":
            raise PermissionDenied("Only employees can create products.")

        # Must have Django add permission (from group)
        if not user.has_perm("products.add_product"):
            raise PermissionDenied("You do not have permission to add products.")

        # If all checks pass
        serializer.save(added_by=user)