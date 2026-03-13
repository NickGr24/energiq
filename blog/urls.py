from django.urls import path
from django.utils.translation import gettext_lazy as _
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.blog_list, name='list'),
    path(_('tag/<slug:tag_slug>/'), views.blog_list, name='list_by_tag'),
    path('<slug:slug>/', views.blog_detail, name='detail'),
]
