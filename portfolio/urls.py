from django.urls import path
from .views import ProjectListAPIView,TechListAPIView,ExperienceList,MessageCreateAPIView

urlpatterns = [
    path('projects/', ProjectListAPIView.as_view(), name='project-list'),
    path('api/techs/', TechListAPIView.as_view(), name='tech-list'),
    path('api/experience/', ExperienceList.as_view(), name='experience-list'),
    path('api/messages/', MessageCreateAPIView.as_view(), name='message-create'),
]
