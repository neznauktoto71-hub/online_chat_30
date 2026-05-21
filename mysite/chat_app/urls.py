from .views import (UserProfileViewSet, HashTagViewSet, CityViewSet, GroupViewSet,
                    ChatGroupViewSet, PostViewSet, PostImageViewSet, PostVideoViewSet,
                    PersonalChatViewSet, StoryViewSet, StoryMarkViewSet, HistoryViewSet,
                    FollowingViewSet, FavoriteViewSet, CustomLoginView, RegisterView, LogoutView)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()

router.register('user_profile', UserProfileViewSet, basename='user-profile')
router.register('hashtag', HashTagViewSet, basename='hashtag')
router.register('city', CityViewSet, basename='city')
router.register('group', GroupViewSet, basename='group')
router.register('chat_group', ChatGroupViewSet, basename='chat-group')
router.register('post', PostViewSet, basename='post')
router.register('post_image', PostImageViewSet, basename='post-image')
router.register('post_video', PostVideoViewSet, basename='post-video')
router.register('personal_chat', PersonalChatViewSet, basename='personal-chat')
router.register('story', StoryViewSet, basename='story')
router.register('story_mark', StoryMarkViewSet, basename='story-mark')
router.register('history', HistoryViewSet, basename='history')
router.register('following', FollowingViewSet, basename='following')
router.register('favorite', FavoriteViewSet, basename='favorite')


urlpatterns = [

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('', include(router.urls))
]

