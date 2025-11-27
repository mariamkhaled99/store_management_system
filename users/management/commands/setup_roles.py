from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from products.models import Product
from orders.models import Order
from users.models import User


# def setup_groups_and_permissions():
#     # Groups
#     employee_group, _ = Group.objects.get_or_create(name="employee")
#     customer_group, _ = Group.objects.get_or_create(name="customer")

#     # Content types
#     product_ct = ContentType.objects.get_for_model(Product)
#     order_ct = ContentType.objects.get_for_model(Order)
#     user_ct = ContentType.objects.get_for_model(User)

#     # All product perms
#     product_perms = Permission.objects.filter(content_type=product_ct)

#     # All order perms EXCEPT delete
#     order_perms = Permission.objects.filter(content_type=order_ct).exclude(codename="delete_order")

#     # User perms: only view + change
#     user_perms = Permission.objects.filter(
#         content_type=user_ct,
#         codename__in=["view_user", "change_user"]
#     )


#     # ? all product permissions 
#     # ? all order permissions except delete
#     # ? view and change user info
#     # Assign staff perms
#     employee_group.permissions.set(
#         list(product_perms) +
#         list(order_perms) +
#         list(user_perms)
#     )

#     # Customer perms
#      # ? view products only
#     # ? add and view own orders only
#     # ? if status is not completed or shipped
#     # ? create and edit its only user profile
#     customer_group.permissions.set([
#         Permission.objects.get(codename="view_product"),
#         Permission.objects.get(codename="add_order"),
#         Permission.objects.get(codename="view_order"),
#         Permission.objects.get(codename="change_order"),
#         Permission.objects.get(codename="view_user"),
#         Permission.objects.get(codename="change_user"),
#     ])



from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from products.models import Product
from orders.models import Order
from users.models import User


class Command(BaseCommand):
    help = "Setup groups and permissions for employee & customer"

    def handle(self, *args, **kwargs):
        self.stdout.write("Setting up groups and permissions...")

        # Create groups
        employee_group, _ = Group.objects.get_or_create(name="employee")
        customer_group, _ = Group.objects.get_or_create(name="customer")

        # Content types
        product_ct = ContentType.objects.get_for_model(Product)
        order_ct = ContentType.objects.get_for_model(Order)
        user_ct = ContentType.objects.get_for_model(User)

        # Permissions
        product_perms = Permission.objects.filter(content_type=product_ct)

        order_perms = Permission.objects.filter(content_type=order_ct).exclude(
            codename="delete_order"
        )

        user_perms = Permission.objects.filter(
            content_type=user_ct,
            codename__in=["view_user", "change_user"]
        )

        # Assign employee perms
        employee_group.permissions.set(
            list(product_perms) +
            list(order_perms) +
            list(user_perms)
        )

        # Customer perms (basic)
        customer_group.permissions.set([
            Permission.objects.get(codename="view_product"),
            Permission.objects.get(codename="add_order"),
            Permission.objects.get(codename="view_order"),
            Permission.objects.get(codename="change_order"),
            Permission.objects.get(codename="view_user"),
            Permission.objects.get(codename="change_user"),
        ])

        self.stdout.write(self.style.SUCCESS("✓ Groups and permissions set successfully!"))
