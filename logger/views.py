from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import UserProfile, DecisionLog, CognitivePrompt
from .forms import UserProfileForm, DecisionLogForm, CustomUserCreationForm
from django.db.models import Avg

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'logger/home.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('setup_profile')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def setup_profile(request):
    try:
        profile = request.user.userprofile
        return redirect('dashboard')
    except UserProfile.DoesNotExist:
        pass

    if request.method == 'POST':
        form = UserProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('dashboard')
    else:
        form = UserProfileForm()
    return render(request, 'logger/setup_profile.html', {'form': form})

@login_required
def dashboard(request):
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        return redirect('setup_profile')

    user_logs = DecisionLog.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    # Community Insights: Aggregating by profession
    community_logs = DecisionLog.objects.filter(user__userprofile__profession=profile.profession)
    
    avg_regret = community_logs.aggregate(Avg('regret_rating'))['regret_rating__avg'] or 0
    avg_regret = round(avg_regret, 1)

    common_situations = community_logs.filter(regret_rating__gte=6).values_list('situation', flat=True).distinct()[:5]
    
    cognitive_prompts = CognitivePrompt.objects.all()[:3] # We'll just show random/top 3 prompts for MVP

    context = {
        'profile': profile,
        'user_logs': user_logs,
        'avg_regret': avg_regret,
        'common_situations': common_situations,
        'cognitive_prompts': cognitive_prompts,
        'total_community_logs': community_logs.count(),
    }
    return render(request, 'logger/dashboard.html', context)

@login_required
def log_decision(request):
    if request.method == 'POST':
        form = DecisionLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.save()
            return redirect('dashboard')
    else:
        form = DecisionLogForm()
    return render(request, 'logger/log_decision.html', {'form': form})
