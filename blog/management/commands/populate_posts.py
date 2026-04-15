from django.core.management.base import BaseCommand
from blog.models import Post
from.populate_categories import Category
import random
class Command (BaseCommand):
    help="This command inserts data into the database"
    def  handle(self, *args, **options):
        Post.objects.all().delete()
        titles=[
            "First Post",
            "Second Post",
            "Third Post",
            "Fourth Post",
            "Fifth Post"
        ]
        contents=[
            "This is the content of the first post.",
            "This is the content of the second post.",
            "This is the content of the third post.",
            "This is the content of the fourth post.",
            "This is the content of the fifth post."
        ]
        
        img_urls=["https://picsum.photos/id/1/200/300",
                 "https://picsum.photos/id/2/200/300",
                 "https://picsum.photos/id/3/200/300",
                 "https://picsum.photos/id/4/200/300",
                 "https://picsum.photos/id/5/200/300"]
        
        categories=Category.objects.all()
        for title ,content ,url in zip(titles,contents,img_urls):
            category = random.choice(categories)
            Post.objects.create(title=title,content=content,img_url=url,category=category)
        
        self.stdout.write(self.style.SUCCESS("Post created successfully"))