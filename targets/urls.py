from django.urls import path
from . import views

urlpatterns = [
    path('sources/', views.InfoSourceList.as_view(), name='source-list'),
    path('sources/<int:pk>/', views.InfoSourceDetail.as_view(), name='source-detail'),
    path('targets/', views.TargetList.as_view(), name='target-list'),
    path('targets/<int:pk>/', views.TargetDetail.as_view(), name='target-detail'),
]