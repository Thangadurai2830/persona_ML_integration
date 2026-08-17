import os
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import (
    CustomUserCreationForm,
    LoginForm,
    PredictionForm,
    FileSendForm
)
from .models import CustomUser, FileShare
from .ml_model_utils import predict_cluster, predict_value_from_regression


# ============================================
# ✅ Test View - Simple HTML response
# ============================================
def test_view(request):
    """Simple test view to check if Django is working"""
    from django.http import HttpResponse
    return HttpResponse("""
    <html>
    <head><title>Test Page</title></head>
    <body>
        <h1>✅ Django is Working!</h1>
        <p>This is a test page to verify Django functionality.</p>
        <a href="/">Go to Homepage</a>
    </body>
    </html>
    """)


# ============================================
# ✅ Home View – Public ML Prediction Demo
# ============================================
def home(request):
    """Home view with enhanced ML prediction and personalized suggestions"""
    try:
        result = None
        insights = None
        error_message = None
        
        if request.method == 'POST':
            form = PredictionForm(request.POST)
            if form.is_valid():
                try:
                    age = form.cleaned_data['age']
                    gender = form.cleaned_data['gender']
                    income = form.cleaned_data['income']
                    spending_score = form.cleaned_data['spending_score']

                    # Get ML predictions with enhanced scoring
                    cluster = predict_cluster(age, gender, income, spending_score)
                    regression = predict_value_from_regression(age, gender, income, spending_score)
                    
                    # Import enhanced ML utilities
                    from .ml_model_utils import get_persona_insights

                    result = {
                        'cluster': cluster,
                        'regression_prediction': round(regression, 2)
                    }
                    
                    # Get personalized insights and suggestions
                    insights = get_persona_insights(cluster, age, income, spending_score, regression)
                    
                    # If user is logged in, save to database
                    if request.user.is_authenticated:
                        from .models import ClusterInput
                        ClusterInput.objects.create(
                            age=age,
                            gender='M' if gender == 'Male' else 'F',
                            income=income,
                            spending_score=spending_score,
                            predicted_cluster=cluster,
                            submitted_by=request.user
                        )
                        
                except Exception as e:
                    error_message = f"Prediction error: {str(e)}"
                    print(f"Prediction error: {e}")
            else:
                error_message = "Please fill all fields correctly"
        else:
            form = PredictionForm()
        
        # Add CSS classes to form fields
        for field in form.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        
        context = {
            'form': form, 
            'result': result,
            'insights': insights,
            'error_message': error_message
        }
        
        return render(request, 'user_app/home_production.html', context)
        
    except Exception as e:
        # Return detailed error information for debugging
        from django.http import HttpResponse
        import traceback
        error_details = f"""
        <html>
        <head><title>Debug Error</title></head>
        <body>
            <h1>Error in home view:</h1>
            <p><strong>Error:</strong> {str(e)}</p>
            <h2>Full Traceback:</h2>
            <pre>{traceback.format_exc()}</pre>
        </body>
        </html>
        """
        return HttpResponse(error_details, status=500)


# ============================================
# ✅ Registration View
# ============================================
def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Registration successful. Please log in.")
            return redirect('login')
        else:
            messages.error(request, "❌ Registration failed. Please fix the errors.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'user_app/register.html', {'form': form})


# ============================================
# ✅ Login View
# ============================================
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user:
                login(request, user)
                messages.success(request, "✅ Login successful.")
                return redirect('dashboard')
            else:
                messages.error(request, "❌ Invalid username or password.")
    else:
        form = LoginForm()
    return render(request, 'user_app/login.html', {'form': form})


# ============================================
# ✅ Logout View
# ============================================
def logout_view(request):
    logout(request)
    messages.info(request, "🔒 You have been logged out.")
    return redirect('login')


# ============================================
# ✅ Dashboard View
# ============================================
@login_required
def dashboard_view(request):
    return render(request, 'user_app/dashboard.html')


# ============================================
# ✅ Send File View
# ============================================
@login_required
def send_file_view(request):
    if request.method == 'POST':
        form = FileSendForm(request.POST, request.FILES)
        if form.is_valid():
            receiver_username = form.cleaned_data['receiver_username']
            uploaded_file = form.cleaned_data['file']

            try:
                receiver = CustomUser.objects.get(username=receiver_username)
                FileShare.objects.create(sender=request.user, receiver=receiver, file=uploaded_file)
                messages.success(request, "📁 File sent successfully.")
                return redirect('send_file')
            except CustomUser.DoesNotExist:
                messages.error(request, "⚠️ Receiver does not exist.")
    else:
        form = FileSendForm()
    return render(request, 'user_app/send_file.html', {'form': form})


# ============================================
# ✅ Inbox – Received Files
# ============================================
@login_required
def received_files_view(request):
    files = FileShare.objects.filter(receiver=request.user).order_by('-sent_at')
    return render(request, 'user_app/inbox.html', {'files': files})


# ============================================
# ✅ Unified Prediction View (Home or Predict page)
# ============================================
@login_required
def predict_view(request, template='user_app/predict.html'):
    result = None
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            age = form.cleaned_data['age']
            gender = form.cleaned_data['gender']
            income = form.cleaned_data['income']
            spending_score = form.cleaned_data['spending_score']

            cluster = predict_cluster(age, gender, income, spending_score)
            regression = predict_value_from_regression(age, gender, income, spending_score)

            result = {
                'cluster': cluster,
                'regression_prediction': round(regression, 2)
            }
    else:
        form = PredictionForm()
    return render(request, template, {'form': form, 'result': result})


# ============================================
# ✅ View Profile
# ============================================
@login_required
def view_profile_view(request):
    return render(request, 'user_app/view_profile.html')


# ============================================
# ✅ Result View
# ============================================
@login_required
def result_view(request):
    return render(request, 'user_app/result.html')


# ============================================
# ✅ Cluster Input View
# ============================================
@login_required
def cluster_input_view(request):
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            age = form.cleaned_data['age']
            gender = form.cleaned_data['gender']
            income = form.cleaned_data['income']
            spending_score = form.cleaned_data['spending_score']
            
            # Save to ClusterInput model
            from .models import ClusterInput
            cluster_input = ClusterInput.objects.create(
                age=age,
                gender='M' if gender == 'Male' else 'F',
                income=income,
                spending_score=spending_score,
                submitted_by=request.user
            )
            
            # Predict cluster
            cluster = predict_cluster(age, gender, income, spending_score)
            cluster_input.predicted_cluster = cluster
            cluster_input.save()
            
            # Redirect to result with cluster info
            request.session['cluster_data'] = {
                'cluster': cluster,
                'age': age,
                'gender': gender,
                'income': income,
                'spending_score': spending_score
            }
            
            return redirect('cluster_result')
    else:
        form = PredictionForm()
    
    return render(request, 'user_app/cluster_input.html', {'form': form})


# ============================================
# ✅ Cluster Predict View
# ============================================
@login_required
def cluster_predict_view(request):
    return render(request, 'user_app/cluster_predict.html')


# ============================================
# ✅ Cluster Result View
# ============================================
@login_required
def cluster_result_view(request):
    cluster_data = request.session.get('cluster_data', {})
    
    if cluster_data:
        from .ml_model_utils import get_cluster_recommendations
        recommendations = get_cluster_recommendations(cluster_data.get('cluster', 0))
        
        context = {
            'cluster_data': cluster_data,
            'recommendations': recommendations
        }
    else:
        context = {}
    
    return render(request, 'user_app/cluster_result.html', context)


# ============================================
# ✅ Recommendation View
# ============================================
@login_required
def recommendation_view(request):
    return render(request, 'user_app/recommendation.html')


# ============================================
# ✅ Predict Cluster View (Alternative)
# ============================================
@login_required
def predict_cluster_view(request):
    return predict_view(request, template='user_app/predict_cluster.html')
