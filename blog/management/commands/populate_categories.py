from django.core.management.base import BaseCommand
from blog.models import Category

class Command (BaseCommand):
    help="This command inserts data into the database"
    def  handle(self, *args, **options):
        Category.objects.all().delete()
        categories=["Sports","Health Care", "Science", "Politics","Economy"]
        for category_name in categories:
            Category.objects.create(name=category_name)
        
        self.stdout.write(self.style.SUCCESS("Post created successfully"))