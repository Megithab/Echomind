from django.contrib import admin
from .models import Category, Post, AIResponse, Comment

admin.site.register(Category)
admin.site.register(Post)
admin.site.register(AIResponse)
admin.site.register(Comment)

