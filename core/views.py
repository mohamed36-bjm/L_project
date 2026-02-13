from django.shortcuts import render, redirect
from .models import User, CoachProfile, AthleteProfile

# Create your views here.
def home(request):
    return render(request, 'core/home.html')


def signup_view(request):
    if request.method == 'POST':
       # AbstractUser user
        u_name = request.POST.get('username')
        u_email = request.POST.get('email')
        u_pass = request.POST.get('password')
        u_phone = request.POST.get('phone')
        user_type = request.POST.get('user_type') 

        # creation user
        user = User.objects.create_user(
            username=u_name, 
            email=u_email, 
            password=u_pass, 
            phone=u_phone
        )

        # model user a c
        if user_type == 'coach':
            user.is_coach = True
            user.save()
            CoachProfile.objects.create(
                user=user,
                specialite=request.POST.get('specialite'),
                bio=request.POST.get('bio'),
                certificat=request.FILES.get('certificat')
            )
        else:
            user.is_athlete = True
            user.save()
            AthleteProfile.objects.create(
                user=user,
                age=request.POST.get('age'),
                height=request.POST.get('height'),
                weight=request.POST.get('weight'),
                cas_medicale=request.POST.get('cas_medicale')
            )
        return redirect('home')

    return render(request, 'core/signup.html')
