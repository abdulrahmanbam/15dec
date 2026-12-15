from django.shortcuts import render
from rest_framework import generics
from .models import BlogPost
from .serializers import BlogPostSerializer
# Create your views here.

class BlogPostListCreateView(generics.ListCreateAPIView):
    queryset = BlogPost.objects.order_by('-published_date', '-id')
    serializer_class = BlogPostSerializer