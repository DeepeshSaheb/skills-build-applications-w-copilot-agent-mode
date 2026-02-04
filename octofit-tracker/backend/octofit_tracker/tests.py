from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class ModelSmokeTest(TestCase):
    def setUp(self):
        self.team = Team.objects.create(name='Test Team')
        self.user = User.objects.create(email='test@example.com', name='Test User', team=self.team)
        self.activity = Activity.objects.create(user=self.user, type='Run', duration=10)
        self.workout = Workout.objects.create(user=self.user, description='Test Workout', calories=100)
        self.leaderboard = Leaderboard.objects.create(team=self.team, points=50)

    def test_team_str(self):
        self.assertEqual(str(self.team), 'Test Team')

    def test_user_str(self):
        self.assertEqual(str(self.user), 'Test User')

    def test_activity_str(self):
        self.assertIn('Test User', str(self.activity))

    def test_workout_str(self):
        self.assertIn('Test User', str(self.workout))

    def test_leaderboard_str(self):
        self.assertIn('Test Team', str(self.leaderboard))
