from django.contrib import admin
from .models import Post,Category

#customized Admin Interface to display only title and content

class PostAdmin(admin.ModelAdmin):
    list_display = ["title","content"]   #display Fields
    search_fields = ["title","content"]  #search Fields

admin.site.register(Post,PostAdmin)
admin.site.register(Category)
