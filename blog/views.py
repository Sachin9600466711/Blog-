from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.urls import reverse
from django.db import connection  # ✅ Use Django-managed DB connection
from .models import Post
import logging
from django.http import Http404
from django.core.paginator import Paginator
from .forms import ContactForm,RegisterForm
import logging
#cur=connection.cursor()

#def get_posts():
#
 #   cur.execute('''SELECT * FROM blog''')
  #  rows = cur.fetchall()

   # return [{
    #        'id': row[0],
       #     'title': row[1],
       #     'content': row[2]
       # } for row in rows]

def index(request):
    blog_title = "My Blog"
    all_posts = Post.objects.all()
    paginator=Paginator(all_posts,3)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render(request, "blog/index.html", {
        "page_obj": page_obj,
        "blog_title": blog_title
    })

def details(request, slug):
    try:
        post=Post.objects.get(slug=slug)
        related_posts=Post.objects.filter(category=post.category).exclude(pk=post.id)
    except Post.DoesNotExist:
        raise Http404("Post not exist")
    return render(request,'blog/details.html',{'post':post,'related_posts':related_posts})


def old_url_redirect(request):
    return redirect(reverse("blog:new_page_url"))

def new_url_view(request):
    return HttpResponse("This is the new URL")

def contact_view(request, logger=None):
    if request.method=="POST":
        form=ContactForm(request.POST)
        name=request.POST.get('name')
        message=request.POST.get('message')
        email=request.POST.get('email')


        if form.is_valid():
            successmessage="The email has been sent sucessfully"
            logger=logging.getLogger("TESTING")
            logger.debug(f"Post data is {form.cleaned_data['name']}, {form.cleaned_data['email']}, {form.cleaned_data['message']}")
            return render(request,'blog/contact.html',{'form':form,'name':name,'email':email,'message':message,'success':successmessage})
        else:
            logger.debug("form value Failure")
        return render(request,'blog/contact.html',{'form':form,'name':name,'email':email,'message':message})
    return render(request,'blog/contact.html')

def register(request):
    success = None
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            success = "Registered Successfully"
            print(success)   # only prints when saved
        else:
            # Print the exact errors to debug
            print("Form errors:", form.errors.as_json())
    else:
        form = RegisterForm()

    return render(request, "blog/register.html", {"form": form, "success": success})
