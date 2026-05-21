from .models import (UserProfile, HashTag, City, Group, ChatGroup,
                     Post, PostImage, PostVideo, PersonalChat, Story, StoryMark,
                     History, Favorite, Following)
from rest_framework import serializers

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class HashTagSerializers(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = '__all__'


class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'


class GroupSerializers(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = '__all__'


class ChatGroupSerializers(serializers.ModelSerializer):
    class Meta:
        model = ChatGroup
        fields = '__all__'


class PostSerializers(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'


class PostImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostImage
        fields = '__all__'


class PostVideoSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostVideo
        fields = '__all__'


class PersonalChatSerializers(serializers.ModelSerializer):
    class Meta:
        model = PersonalChat
        fields = '__all__'


class StorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Story
        fields = '__all__'


class StoryMarkSerializers(serializers.ModelSerializer):
    class Meta:
        model = StoryMark
        fields = '__all__'


class HistorySerializers(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'


class FollowingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Following
        fields = '__all__'


class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'
