from django.shortcuts import render, get_object_or_404
from .models import Category, Post

def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')
    context = {
        'hot_posts': hot_posts,
        'posts': posts
    }
    return render(request, "index.html", context)
