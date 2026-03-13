from django.shortcuts import render, get_object_or_404
from .models import BlogPost, Tag


def blog_list(request, tag_slug=None):
    posts = BlogPost.objects.filter(published=True)
    tag = None

    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        posts = posts.filter(tags__in=[tag])

    tags = Tag.objects.all()
    recent_posts = BlogPost.objects.filter(published=True)[:5]

    context = {
        'posts': posts,
        'tag': tag,
        'tags': tags,
        'recent_posts': recent_posts,
    }
    return render(request, 'blog/list.html', context)


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, published=True)
    tags = Tag.objects.all()
    recent_posts = BlogPost.objects.filter(published=True).exclude(id=post.id)[:5]

    context = {
        'post': post,
        'tags': tags,
        'recent_posts': recent_posts,
    }
    return render(request, 'blog/detail.html', context)
