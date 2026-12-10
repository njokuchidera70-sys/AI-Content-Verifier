from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import UploadForm
from .c2pa_reader import read_credentials
from .models import Scan


def home(request):
    return render(request, "home.html")


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


@login_required
def upload(request):
    result = None
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data["image"]
            scan = Scan.objects.create(
                user=request.user,
                image=image,
                verdict=Scan.Verdict.NO_CREDENTIALS,
            )
            found = read_credentials(scan.image.path)
            scan.verdict = found["verdict"]
            scan.signer = found["signer"]
            scan.generator_tool = found["generator_tool"]
            scan.details = found["details"]
            scan.save()
            result = {
                "name": image.name,
                "size_kb": round(image.size / 1024),
                "scan": scan,
            }
    else:
        form = UploadForm()
    return render(request, "upload.html", {"form": form, "result": result})

@login_required
def my_scans(request):
    scans = Scan.objects.filter(user=request.user)
    return render(request, "my_scans.html", {"scans": scans})

@login_required
def scan_detail(request, pk):
    scan = get_object_or_404(Scan, pk=pk, user=request.user)
    return render(request, "scan_detail.html", {"scan": scan})