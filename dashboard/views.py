from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render

def superuser_required(view):
    return user_passes_test(lambda u: u.is_superuser)(view)

@superuser_required
def dashboard_home(request):
    return render(request, 'dashboard/home.html')