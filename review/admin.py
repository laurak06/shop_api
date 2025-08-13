from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Like, Comment, Favorite
# Register your models here.

admin.site.register(Like)
admin.site.register(Comment)
admin.site.register(Favorite)