import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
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
    
    # Chart Data Preparation
    chart_logs = DecisionLog.objects.filter(user=request.user).order_by('-created_at')[:20][::-1]
    chart_labels = [log.created_at.strftime('%m-%d %H:%M') for log in chart_logs]
    chart_data = [log.regret_rating for log in chart_logs]
    
    # Community Insights: Aggregating by profession
    community_logs = DecisionLog.objects.filter(user__userprofile__profession=profile.profession)
    
    avg_regret = community_logs.aggregate(Avg('regret_rating'))['regret_rating__avg'] or 0
    avg_regret = round(avg_regret, 1)

    common_situations = community_logs.filter(regret_rating__gte=6).values_list('situation', flat=True).distinct()[:5]
    
    cognitive_prompts = CognitivePrompt.objects.all()[:3] # We'll just show random/top 3 prompts for MVP

    context = {
        'profile': profile,
        'user_logs': user_logs,
        'chart_labels': json.dumps(chart_labels),
        'chart_data': json.dumps(chart_data),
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

@login_required
def log_history(request):
    logs_list = DecisionLog.objects.filter(user=request.user).order_by('-created_at')
    paginator = Paginator(logs_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'logger/log_history.html', {'page_obj': page_obj})

@login_required
def edit_log(request, log_id):
    log_entry = get_object_or_404(DecisionLog, id=log_id, user=request.user)
    if request.method == 'POST':
        form = DecisionLogForm(request.POST, instance=log_entry)
        if form.is_valid():
            form.save()
            return redirect('log_history')
    else:
        form = DecisionLogForm(instance=log_entry)
    return render(request, 'logger/edit_log.html', {'form': form, 'log': log_entry})

@login_required
def delete_log(request, log_id):
    log_entry = get_object_or_404(DecisionLog, id=log_id, user=request.user)
    if request.method == 'POST':
        log_entry.delete()
        return redirect('log_history')
    return render(request, 'logger/delete_log.html', {'log': log_entry})
