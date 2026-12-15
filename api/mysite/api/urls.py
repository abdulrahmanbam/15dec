from django.urls import path
from . import views

urlpatterns = [
    path('blogposts/', views.BlogPostListCreateView.as_view(), name='blogpost-list-create'),
]