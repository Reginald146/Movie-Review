from django.urls import path
from . import views

urlpatterns = [
     path('', views.home, name='home'),
     path('register/', views.register_view, name='register'),
     path('login/', views.login_view, name='login'),
     path('logout/', views.logout_view, name='logout'),
     path('review/<int:movie_id>/submit/', views.submit_review, name='submit_review'),
     path('movie/<int:movie_id>/reviews/', views.movie_reviews, name='movie_reviews'),
     path('review/<int:review_id>/<str:reaction>/', views.react_to_review, name='react_to_review'),
     
]