from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, LeaderboardEntry, Workout
from datetime import date

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Clear existing data
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        LeaderboardEntry.objects.all().delete()
        Workout.objects.all().delete()

        # Create users (superheroes)
        users_data = [
            {'username': 'ironman', 'email': 'tony@avengers.com', 'password': 'ironman123'},
            {'username': 'spiderman', 'email': 'peter@avengers.com', 'password': 'spidey123'},
            {'username': 'superman', 'email': 'clark@dc.com', 'password': 'superman123'},
            {'username': 'batman', 'email': 'bruce@dc.com', 'password': 'batman123'},
            {'username': 'thor', 'email': 'thor@avengers.com', 'password': 'thor123'},
        ]
        
        users = []
        for data in users_data:
            user = User(**data)
            user.save()
            users.append(user)
            self.stdout.write(f'Created user: {user.username}')

        # Create teams (Marvel and DC)
        team_marvel = Team(
            name='Team Marvel',
            members=['ironman', 'spiderman', 'thor']
        )
        team_marvel.save()
        
        team_dc = Team(
            name='Team DC',
            members=['superman', 'batman']
        )
        team_dc.save()
        self.stdout.write('Created teams: Team Marvel, Team DC')

        # Create activities
        activities_data = [
            {'user': 'ironman', 'activity_type': 'Running', 'duration': 30.0, 'date': date(2024, 1, 15)},
            {'user': 'spiderman', 'activity_type': 'Web Slinging', 'duration': 45.0, 'date': date(2024, 1, 15)},
            {'user': 'superman', 'activity_type': 'Flying', 'duration': 60.0, 'date': date(2024, 1, 15)},
            {'user': 'batman', 'activity_type': 'Martial Arts', 'duration': 90.0, 'date': date(2024, 1, 16)},
            {'user': 'thor', 'activity_type': 'Hammer Training', 'duration': 40.0, 'date': date(2024, 1, 16)},
        ]
        
        for data in activities_data:
            activity = Activity(**data)
            activity.save()
            self.stdout.write(f'Created activity: {activity.user} - {activity.activity_type}')

        # Create leaderboard
        leaderboard_data = [
            {'user': 'superman', 'score': 950},
            {'user': 'ironman', 'score': 875},
            {'user': 'thor', 'score': 820},
            {'user': 'batman', 'score': 790},
            {'user': 'spiderman', 'score': 680},
        ]
        
        for data in leaderboard_data:
            entry = LeaderboardEntry(**data)
            entry.save()
            self.stdout.write(f'Created leaderboard entry: {entry.user} - {entry.score}')

        # Create workouts
        workouts_data = [
            {'name': 'Hero Cardio', 'description': 'High intensity cardio workout for superheroes', 'duration': 30},
            {'name': 'Strength Training', 'description': 'Build strength like Thor with this workout', 'duration': 45},
            {'name': 'Agility Course', 'description': 'Spider-Man agility and flexibility training', 'duration': 40},
            {'name': 'Endurance Run', 'description': 'Long distance endurance training', 'duration': 60},
            {'name': 'Combat Training', 'description': 'Batman style combat and defense techniques', 'duration': 50},
        ]
        
        for data in workouts_data:
            workout = Workout(**data)
            workout.save()
            self.stdout.write(f'Created workout: {workout.name}')

        self.stdout.write(self.style.SUCCESS('Successfully populated the octofit_db database!'))
