from django.contrib import admin

from .models import Comment, Issue

admin.site.register(Issue)
admin.site.register(Comment)
