from django.urls import path
from .import views

urlpatterns = [
    path('keywords/', views.KeywordCreateView.as_view(), name='keyword-create'),
    path('scan/', views.ScanView.as_view(), name='flag-list'),
    path('flags/', views.FlagListView.as_view(), name='flag-update'),
    path('flags/<int:pk>/', views.FlagUpdateView.as_view(), name='flag-update'),
]