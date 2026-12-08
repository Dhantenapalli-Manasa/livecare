from django.shortcuts import render, redirect
from django.db import IntegrityError, transaction
from django.contrib.auth.hashers import check_password, make_password
from .models import user as User, AdminUser
from django.contrib import messages


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        address = request.POST.get('address', '').strip()
        values = {'username': username, 'email': email, 'address': address}

        if not username or not email or not password1:
            return render(request, 'registration.html', {
                'error': 'Please complete all required fields.',
                'values': values,
            })
        if password1 != password2:
            return render(request, 'registration.html', {
                'error': 'Passwords do not match.',
                'values': values,
            })
        if User.objects.filter(email__iexact=email).exists():
            return render(request, 'registration.html', {
                'error': 'An account with that email already exists. Please log in or use another email.',
                'values': values,
            })
        if User.objects.filter(username=username).exists():
            return render(request, 'registration.html', {
                'error': 'That username is already in use.',
                'values': values,
            })

        try:
            with transaction.atomic():
                account = User.objects.create(
                    username=username,
                    email=email,
                    password1=make_password(password1),
                    password2='',
                    address=address,
                )
        except IntegrityError:
            return render(request, 'registration.html', {
                'error': 'An account with that email already exists. Please log in or use another email.',
                'values': values,
            })

        request.session['user_id'] = account.id
        request.session['username'] = account.username
        return redirect('home')
    return render(request, 'registration.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", '').strip()
        password = request.POST.get("password", '')

        try:
            account = User.objects.get(username=username)
        except User.DoesNotExist:
            messages.error(request, "Invalid username or password.")
            return redirect("login")

        if check_password(password, account.password1):
            request.session["user_id"] = account.id
            request.session["username"] = account.username
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")
def logout_view(request):
    request.session.flush()
    return redirect("login")

def admin_registration(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        AdminUser.objects.create(
            username=username,
            email=email,
            password=password
        )

        return redirect("admin_login")  # You can create admin login view later

    return render(request, "admin_registration.html")   
def admin_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            admin = AdminUser.objects.get(email=email)

            if admin.password == password:
                # store session
                request.session["admin_id"] = admin.id
                request.session["admin_username"] = admin.username
                
                messages.success(request, "Login successful!")
                return redirect("home")    # redirect to admin dashboard
            else:
                messages.error(request, "Incorrect password.")
                return redirect("admin_login")

        except AdminUser.DoesNotExist:
            messages.error(request, "Admin with this email does not exist.")
            return redirect("admin_login")

    return render(request, "admin_login.html")
def admin_logout(request):
    request.session.flush()
    return redirect("admin_login")



def home(request):
    return render(request, 'landing.html', {
        'username': request.session.get('username'),
    })

def location(request):
    return render(request, 'location.html')

def login(request):
    return render(request, 'login.html')

def bookingappointment(request):
    return render(request, 'bookingappointment.html')

def medicalrecords(request):
    return render(request, 'medicalrecords.html')

def registration(request):
    return render(request,'registration.html')

def emergency(request):
    return render(request, 'emergency.html')

def hospitalavailable(request):
    return render(request,'hospitalavailable.html')

def ai_assisstance(request):
    return render(request, 'ai-assisstance.html')

def userprofile(request):
    return render(request, 'userprofile.html')

def started(request):
    return render(request, 'started.html')

def specialist(request):
    return render(request,'specialist.html')

def privacy(request):
    return render(request, 'privacy.html')

def termsofservice(request):
    return render(request, 'termsofservice.html')
def contactus(request):
    return render(request, 'contactus.html')
def aboutus(request):
    return render(request, 'aboutus.html')

