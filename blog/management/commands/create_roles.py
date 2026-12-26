from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand
ROLES = {
 "Author": ["add_post"],
 "Editor": ["publish_post"],
}
class Command(BaseCommand):
 help = "Create the Author and Editor groups"
 def handle(self, *args, **options):
  for group_name, codenames in ROLES.items():
    group, _ = Group.objects.get_or_create(name=group_name)
    group.permissions.set(Permission.objects.filter(codename__in=codenames))
    self.stdout.write(f"{group_name}: {codenames}")
