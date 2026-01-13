import random
import string
from django.urls import reverse
import segno
import io
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_POST, require_http_methods
from django.db.models import F
from django.contrib import messages, auth
from .models import Urls

# Create your views here.
@require_http_methods(["GET", "POST"])
def index(request):
    if request.method == 'POST':
        alias = request.POST.get("alias") or "".join(random.choices(string.ascii_letters, k=6))
        original_url = request.POST.get('original_url').strip()
        username = request.user.username if request.user.is_authenticated else 'anonymous'

        if not original_url:
            messages.error(request, "Original URL is required.")
            return redirect("index")
        
        if Urls.objects.filter(username=username, original_url=original_url).exists():
            messages.error(request, 'Shortened URL already exists for this user.')
            return redirect('index')
        
        if Urls.objects.filter(alias=alias).exists():
            messages.error(request, 'Alias already taken. Please choose another one.')
            return redirect('index')
        
        url = Urls.objects.create(username=username, alias=alias, original_url=original_url)
        
        return redirect(f"{reverse('index')}?created={url.alias}")
    
    context = {}
    if request.user.is_authenticated:
        context["user_urls"] = Urls.objects.filter(username=request.user.username).order_by("-created_at")

    created_alias = request.GET.get("created")
    if created_alias:
        url = get_object_or_404(Urls, alias=created_alias)
        qr = segno.make(url.original_url)
        context.update(
            {
                "alias": url.alias,
                "original_url": url.original_url,
                "preview_src": qr.png_data_uri(scale=6, border=2),
            }
        )

    return render(request, "index.html", context)
    
@require_GET    
def redirect_view(request, alias):
    url = get_object_or_404(Urls, alias=alias)
    Urls.objects.filter(pk=url.pk).update(clicks=F("clicks") + 1)
    return redirect(url.original_url)

@require_POST
def download_qr(request):
    original_url = request.POST.get('original_url')
    qr = segno.make(original_url)
    buf = io.BytesIO()
    qr.save(buf, kind="png", scale=6, border=2)
    buf.seek(0)
    resp = FileResponse(
        buf,
        content_type="image/png",
        as_attachment=True,
        filename="qrcode.png",
    )
    return resp

@require_http_methods(["GET", "POST"])    
def login(request):
    if request.method == 'POST':
        # Placeholder for login logic
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = auth.authenticate(request, username=username, password=password)
        if user is not None:
            auth.login(request, user)
            messages.success(request, 'Logged in successfully.')
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')
    else:
        return render(request, 'login.html')

@require_http_methods(["GET", "POST"])
def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if auth.models.User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
            return redirect('signup')
        elif auth.models.User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('signup')
        else:
            user = auth.models.User.objects.create_user(username=username, email=email, password=password)
            user.save()
            messages.success(request, 'Account created successfully. Please log in.')
            return redirect('login')
    else:
        return render(request, 'signup.html')

@require_POST
def logout(request):
    auth.logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('index')