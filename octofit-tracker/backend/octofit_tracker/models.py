from djongo import models
from bson import ObjectId

class Team(models.Model):
    id = models.ObjectIdField(primary_key=True, editable=False, default=ObjectId)
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name

class User(models.Model):
    id = models.ObjectIdField(primary_key=True, editable=False, default=ObjectId)
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, db_column='team_id')
    def __str__(self):
        return self.name

class Activity(models.Model):
    id = models.ObjectIdField(primary_key=True, editable=False, default=ObjectId)
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')
    type = models.CharField(max_length=50)
    duration = models.IntegerField()  # in minutes
    def __str__(self):
        return f"{self.user.name} - {self.type}"

class Workout(models.Model):
    id = models.ObjectIdField(primary_key=True, editable=False, default=ObjectId)
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')
    description = models.CharField(max_length=200)
    calories = models.IntegerField()
    def __str__(self):
        return f"{self.user.name} - {self.description}"

class Leaderboard(models.Model):
    id = models.ObjectIdField(primary_key=True, editable=False, default=ObjectId)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, db_column='team_id')
    points = models.IntegerField()
    def __str__(self):
        return f"{self.team.name} - {self.points}"
