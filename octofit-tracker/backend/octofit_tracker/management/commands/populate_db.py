from django.core.management.base import BaseCommand
from octofit_tracker import models as app_models
from django.db import connection

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Use raw MongoDB to clear collections to avoid ObjectId issues
        db = connection.cursor().db_conn
        db['octofit_tracker_user'].delete_many({})
        db['octofit_tracker_team'].delete_many({})
        db['octofit_tracker_activity'].delete_many({})
        db['octofit_tracker_leaderboard'].delete_many({})
        db['octofit_tracker_workout'].delete_many({})

        # Create teams
        marvel = app_models.Team.objects.create(name='Marvel')
        dc = app_models.Team.objects.create(name='DC')

        # Create users
        ironman = app_models.User.objects.create(email='ironman@marvel.com', name='Iron Man', team=marvel)
        batman = app_models.User.objects.create(email='batman@dc.com', name='Batman', team=dc)
        superman = app_models.User.objects.create(email='superman@dc.com', name='Superman', team=dc)
        captain = app_models.User.objects.create(email='captain@marvel.com', name='Captain America', team=marvel)

        # Create activities
        app_models.Activity.objects.create(user=ironman, type='Run', duration=30)
        app_models.Activity.objects.create(user=batman, type='Swim', duration=45)
        app_models.Activity.objects.create(user=superman, type='Cycle', duration=60)
        app_models.Activity.objects.create(user=captain, type='Run', duration=25)

        # Create workouts
        app_models.Workout.objects.create(user=ironman, description='Chest day', calories=500)
        app_models.Workout.objects.create(user=batman, description='Leg day', calories=600)
        app_models.Workout.objects.create(user=superman, description='Cardio', calories=400)
        app_models.Workout.objects.create(user=captain, description='Arms', calories=350)

        # Create leaderboard
        app_models.Leaderboard.objects.create(team=marvel, points=850)
        app_models.Leaderboard.objects.create(team=dc, points=1050)

        self.stdout.write(self.style.SUCCESS('octofit_db populated with test data.'))
