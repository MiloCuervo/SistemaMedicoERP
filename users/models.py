from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser): 

    # Override the default fields to match the requirements
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)

    # Set the USERNAME_FIELD to 'username' to use it for authentication
    USERNAME_FIELD = 'username'

    # Set the metadata for the model
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'


# Create a Role model to define permissions for each module
class Role(models.Model):
    # Define permission choices for each module
    PERMISSION_CHOICES = [
        (0, 'No access'),
        (1, 'View only'),
        (2, 'Create and modify'),
    ]
    

    # Define all role fields, including the role name and permissions for each module
    role_name = models.CharField(max_length=50, unique=True)
    customers = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    suppliers = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    materials = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    purchases = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    sales = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    inventory = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    accounting = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    reporting = models.IntegerField(choices=PERMISSION_CHOICES, default=0)

    # Set the metadata for the model
    class Meta:
        db_table = 'roles'
        verbose_name = 'Role'
        verbose_name_plural = 'Roles'
    
    # Define the string representation of the model to return the role name
    def __str__(self):
        return self.role_name


class UserRole(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    class Meta:
        db_table = 'user_roles'
        verbose_name = 'User Role'
        verbose_name_plural = 'User Roles'
        unique_together = ('user_id', 'role')

    def __str__(self):
        return f"{self.user.username} - {self.role.role_name}"