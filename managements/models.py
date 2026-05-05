from django.db import models
from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.dispatch import receiver


@receiver(post_migrate)
def create_user_groups(sender,  **kwargs):
    if sender.name == "management":
        manager_group, created = Group.objects.get_or_create(name="Manager")
        employee_group, created = Group.objects.get_or_create(name="Employee")

        