from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.contrib.auth.models import Group





class UserManager(BaseUserManager):
    def create_user(self, email, password=None, role="user", **extra_fields):
        if not email:
            raise ValueError("Users must have an email")

        email = self.normalize_email(email)

        # If role is passed inside extra_fields, prioritize it
        role_value = extra_fields.pop("role", role)

        user = self.model(email=email, role=role_value, **extra_fields)
        user.set_password(password)
        user.save()

        # Auto assign groups
        if role_value == "employee":
            employee_group, _ = Group.objects.get_or_create(name="employee")
            user.groups.add(employee_group)

        elif role_value == "user":
            customer_group, _ = Group.objects.get_or_create(name="customer")
            user.groups.add(customer_group)

        return user


    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        # add admin role for superuser
        extra_fields.setdefault("role", "employee")
        return self.create_user(email, password, **extra_fields)
    
    



class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ("employee", "Employee"),
        ("user", "User"),
    )
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150)
    date_joined = models.DateTimeField(auto_now_add=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="user")

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    objects = UserManager()

    def __str__(self):
        return self.email

