from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profession = models.CharField(max_length=100)
    location_context = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.user.username} - {self.profession}"

class DecisionLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='decision_logs')
    situation = models.CharField(max_length=200)
    decision_text = models.TextField()
    outcome_text = models.TextField()
    regret_rating = models.IntegerField(choices=[(i, i) for i in range(1, 11)])  # 1 to 10
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.situation} ({self.regret_rating}/10)"

class CognitivePrompt(models.Model):
    situation_target = models.CharField(max_length=200)
    prompt_text = models.TextField()
    
    def __str__(self):
        return self.situation_target
