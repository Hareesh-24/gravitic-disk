from django.contrib import admin
from .models import UserProfile, DecisionLog, CognitivePrompt

admin.site.register(UserProfile)
admin.site.register(DecisionLog)
admin.site.register(CognitivePrompt)
