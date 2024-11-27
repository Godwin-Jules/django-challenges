from django.urls import path
from .views import StartingView, MonthsView, AddGoalView, AddChallengeView, AddSkillView, MonthChallengesView, SingleChallengeView, GoalsView, SkillsView, ChallengesView


urlpatterns = [
    path('', StartingView.as_view(), name='starting'),
    path('months/', MonthsView.as_view(), name='months'),
    path('months/add-goal/', AddGoalView.as_view(), name='add_goal'),
    path('months/add-skill/', AddSkillView.as_view(), name='add_skill'),
    path('months/add-challenge/', AddChallengeView.as_view(), name='add_challenge'),
    path('months/<str:month>/', MonthChallengesView.as_view(), name='challenges'),
    path('months/<str:month>/<slug:slug>/', SingleChallengeView.as_view(), name='challenge'),
    path('goals/', GoalsView.as_view(), name="all_goals"),
    path('skills/', SkillsView.as_view(), name="all_skills"),
    path('challenges/', ChallengesView.as_view(), name='all_challenges'),
]