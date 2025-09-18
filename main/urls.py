from django.urls import path
from .views import LeaderBoardView, StudentPointsView

urlpatterns = [
    path("leaderboard/", LeaderBoardView.as_view(), name="leaderboard"),
    path("student/<str:access_code>/", StudentPointsView.as_view(), name="student-points"),
]
