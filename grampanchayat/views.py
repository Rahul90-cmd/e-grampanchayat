from django.shortcuts import render, redirect, get_object_or_404
from .models import Citizen, Notice
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Yojana, RationNotice, Announcement
from .forms import YojanaForm, RationNoticeForm, AnnouncementForm
from .models import Gallery, Grievance, CertificateRequest
from django.http import HttpResponse
from reportlab.pdfgen import canvas
import io

# 📸 Gallery View
def gallery_view(request):
    images = Gallery.objects.all()
    return render(request, 'gallery.html', {'images': images})


# 📝 Grievance Form
def grievance_view(request):
    if request.method == "POST":
        Grievance.objects.create(
            name=request.POST.get('name'),
            mobile=request.POST.get('mobile'),
            message=request.POST.get('message'),
        )
        return redirect('public_home')
    return render(request, 'grievance.html')


# 📜 Certificate Request + PDF Generate
def certificate_request_view(request):
    if request.method == "POST":
        obj = CertificateRequest.objects.create(
            name=request.POST.get('name'),
            mobile=request.POST.get('mobile'),
            certificate_type=request.POST.get('certificate_type'),
            address=request.POST.get('address'),
        )

        buffer = io.BytesIO()
        p = canvas.Canvas(buffer)
        p.drawString(100, 800, "Gram Panchayat Certificate Request")
        p.drawString(100, 770, f"Name: {obj.name}")
        p.drawString(100, 750, f"Mobile: {obj.mobile}")
        p.drawString(100, 730, f"Type: {obj.certificate_type}")
        p.drawString(100, 710, f"Address: {obj.address}")
        p.save()

        buffer.seek(0)
        return HttpResponse(buffer, content_type='application/pdf')

    return render(request, 'certificate_form.html')

# ---------------- YOJANA ----------------

def yojana_list(request):
    data = Yojana.objects.all()
    return render(request, 'yojana_list.html', {'data': data})

def yojana_add(request):
    form = YojanaForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('yojana_list')
    return render(request, 'form.html', {'form': form, 'title': 'Add Yojana'})

def yojana_delete(request, id):
    obj = get_object_or_404(Yojana, id=id)
    obj.delete()
    return redirect('yojana_list')


# ---------------- RATION ----------------

def ration_list(request):
    data = RationNotice.objects.all()
    return render(request, 'ration_list.html', {'data': data})

def ration_add(request):
    form = RationNoticeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('ration_list')
    return render(request, 'form.html', {'form': form})

def ration_delete(request, id):
    obj = get_object_or_404(RationNotice, id=id)
    obj.delete()
    return redirect('ration_list')


# ---------------- ANNOUNCEMENT ----------------

def announcement_list(request):
    data = Announcement.objects.all()
    return render(request, 'announcement_list.html', {'data': data})

def announcement_add(request):
    form = AnnouncementForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('announcement_list')
    return render(request, 'form.html', {'form': form})

def announcement_delete(request, id):
    obj = get_object_or_404(Announcement, id=id)
    obj.delete()
    return redirect('announcement_list')

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    context = {
        'citizen_count': Citizen.objects.count(),
        'yojana_count': Yojana.objects.filter(is_active=True).count(),
        'ration_count': RationNotice.objects.filter(is_active=True).count(),
        'announcement_count': Announcement.objects.filter(is_active=True).count(),
    }
    return render(request, 'dashboard.html', context)


# ✅ SEARCH + LIST IN ONE FUNCTION
@login_required
def home(request):
    query = request.GET.get('q')

    if query:
        citizens = Citizen.objects.filter(
            Q(name__icontains=query) |
            Q(mobile__icontains=query) |
            Q(address__icontains=query)
        )
    else:
        citizens = Citizen.objects.all()

    return render(request, 'home.html', {
        'citizens': citizens,
        'query': query   # 🔥 IMPORTANT
    })


@login_required
def add_citizen(request):
    if request.method == "POST":
        Citizen.objects.create(
            name=request.POST.get('name'),
            mobile=request.POST.get('mobile'),
            address=request.POST.get('address')
        )
        return redirect('home')

    return render(request, 'add.html')


@login_required
def edit_citizen(request, id):
    citizen = get_object_or_404(Citizen, id=id)

    if request.method == "POST":
        citizen.name = request.POST.get('name')
        citizen.mobile = request.POST.get('mobile')
        citizen.address = request.POST.get('address')
        citizen.save()
        return redirect('home')

    return render(request, 'edit.html', {'citizen': citizen})


@login_required
def delete_citizen(request, id):
    citizen = get_object_or_404(Citizen, id=id)
    citizen.delete()
    return redirect('home')

def yojana_edit(request, id):
    obj = get_object_or_404(Yojana, id=id)
    form = YojanaForm(request.POST or None, request.FILES or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('yojana_list')
    return render(request, 'form.html', {
        'form': form,
        'title': 'योजना संपादित करा'
    })

def ration_edit(request, id):
    obj = get_object_or_404(RationNotice, id=id)
    form = RationNoticeForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('ration_list')
    return render(request, 'form.html', {
        'form': form,
        'title': 'रेशन सूचना संपादित करा'
    })

def announcement_edit(request, id):
    obj = get_object_or_404(Announcement, id=id)
    form = AnnouncementForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('announcement_list')
    return render(request, 'form.html', {
        'form': form,
        'title': 'घोषणा संपादित करा'
    })

# ✅ REPORT SECTION
@login_required
def report_view(request):
    total = Citizen.objects.count()

    return render(request, 'report.html', {
        'total': total,
    })

def public_home(request):
    announcements = Announcement.objects.filter(is_active=True).order_by('-created_at')
    yojanas = Yojana.objects.filter(is_active=True).order_by('-created_at')
    rations = RationNotice.objects.filter(is_active=True).order_by('-date')

    context = {
        'announcements': announcements,
        'yojanas': yojanas,
        'rations': rations
    }

    return render(request, 'public_home.html', context)