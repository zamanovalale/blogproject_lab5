from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),               # Ana səhifə
    path('post/<slug:slug>/', views.post, name='post'),      # Post detallar
    path('about/', views.about, name='about'),               # About səhifəsi
    path('search/', views.search, name='search'),           # Axtarış
    path('postlist/<slug:slug>/', views.postlist, name='postlist'),  # Post list
    path('posts/', views.allposts, name='allposts'),        # Bütün postlar
    path('tags/', views.tags_list, name='tags_list'),       # Tag list səhifəsi
]


