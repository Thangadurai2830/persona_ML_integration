from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # ML prediction home page
    path('test/', views.test_view, name='test'),  # Simple test view
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # File sharing
    path('send-file/', views.send_file_view, name='send_file'),
    path('inbox/', views.received_files_view, name='inbox'),

    # ML Prediction
    path('predict/', views.predict_view, name='predict'),
    path('result/', views.result_view, name='result'),

    # Clustering
    path('cluster-input/', views.cluster_input_view, name='cluster_input'),
    path('cluster-predict/', views.cluster_predict_view, name='cluster_predict'),
    path('cluster-result/', views.cluster_result_view, name='cluster_result'),

    # User profile
    path('view-profile/', views.view_profile_view, name='view_profile'),

    # Recommendation System
    path('recommendation/', views.recommendation_view, name='recommendation'),

    # Cluster-based prediction (optional if separate)
    path('predict-cluster/', views.predict_cluster_view, name='predict_cluster'),
]
