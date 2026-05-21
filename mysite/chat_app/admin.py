from django.contrib import admin
from .models import (UserProfile, HashTag, City, Group, ChatGroup,
                     Post, PostImage, PostVideo, PersonalChat, Story, StoryMark,
                     History, Favorite, Following)

admin.site.register(UserProfile)
admin.site.register(HashTag)
admin.site.register(City)
admin.site.register(Group)
admin.site.register(ChatGroup)
admin.site.register(Post)
admin.site.register(PostImage)
admin.site.register(PostVideo)
admin.site.register(PersonalChat)
admin.site.register(Story)
admin.site.register(StoryMark)
admin.site.register(History)
admin.site.register(Favorite)
admin.site.register(Following)


