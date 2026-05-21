from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG', default='+996')
    age =  models.PositiveSmallIntegerField(default=0, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    profile_image = models.ImageField(upload_to='profile_images/')

class HashTag(models.Model):
    hashtag_name = models.CharField(max_length=32)

class City(models.Model):
    city_name = models.CharField(max_length=32)
    city_url = models.URLField()

class Post(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    hashtag = models.ManyToManyField(HashTag, null=True, blank=True)
    city = models.ManyToManyField(City, null=True, blank=True)

class PostVideo(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    video = models.FileField(upload_to='video_posts/')

class PostImage(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='image_posts/')

class Story(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='owner_story')
    image = models.ImageField(upload_to='image_story/', null=True, blank=True)
    video = models.FileField(upload_to='video_story/', null=True, blank=True)
    text = models.TextField(null=True, blank=True)
    mark = models.ManyToManyField(UserProfile, null=True, blank=True, related_name='mark_user')
    created_at = models.DateTimeField(auto_now_add=True)

class StoryMark(models.Model):
    story = models.ForeignKey(Story, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

class History(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    story = models.ForeignKey(Story, on_delete=models.CASCADE)

class Following(models.Model):
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='follower_user')
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='following_user')

class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

class Group(models.Model):
    group_name = models.CharField(max_length=32)
    group_image = models.ImageField(upload_to='group_images/', null=True, blank=True)
    members = models.ManyToManyField(UserProfile)

    def __str__(self):
        return self.group_name

class ChatGroup(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='personal_chat_images/', null=True, blank=True)
    video = models.FileField(upload_to='personal_chat_video/', null=True, blank=True)
    voice = models.FileField(upload_to='personal_chat_voice', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}'

class PersonalChat(models.Model):
    user_1 = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_1')
    user_2 = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_2')
    text = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='personal_chat_images/', null=True, blank=True)
    video = models.FileField(upload_to='personal_chat_video/', null=True, blank=True)
    voice = models.FileField(upload_to='personal_chat_voice', null=True, blank=True)






