from django.urls import path
from .views import election_list, candidate_list, cast_vote

urlpatterns = [
    path('', election_list, name='election_list'),
    path('<int:election_id>/candidates/', candidate_list, name='candidate_list'),
    path('vote/<int:candidate_id>/', cast_vote, name='cast_vote'),
]
