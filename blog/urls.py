from django.urls import path
from . import views
app_name= 'blog' 


urlpatterns =[
    path("",views.index,name="index"),
    #Here change the Post id into string for slug URL  {post_id=> slug}
    path("post/<str:slug>/",views.details,name="details"),
    path("new_something_url",views.new_url_view,name="new_page_url"),
    path("old_url",views.old_url_redirect,name="old_url"),   
    path("contact",views.contact_view,name="contact"),
    path("register",views.register,name="register")
]