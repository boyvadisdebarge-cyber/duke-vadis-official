from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.staticfiles import finders
from django.contrib.staticfiles.storage import staticfiles_storage
from .models import BookingEnquiry, MediaItem, SiteSettings, Song
HERO_SLIDES = [
    ("images/hero/photo-1.png", "Selected homepage photograph 1", "50% 35%"),
    ("images/hero/photo-2.png", "Selected homepage photograph 2", "50% 35%"),
    ("images/hero/photo-3.png", "Selected homepage photograph 3", "50% 35%"),
    ("images/hero/photo-5.png", "Selected homepage photograph 5", "50% 35%"),
    ("images/hero/photo-10.png", "Selected homepage photograph 10", "50% 35%"),
    ("images/hero/photo-12.png", "Selected homepage photograph 12", "50% 35%"),
]
def hero_slides():
    """Photo slides whose image file is present. Missing files are skipped so the page never errors."""
    slides = []
    for path, alt, pos in HERO_SLIDES:
        try:
            if staticfiles_storage.exists(path) or finders.find(path):
                slides.append({"src": staticfiles_storage.url(path), "alt": alt, "pos": pos})
        except Exception:
            continue
    return slides
def home(request):
    return render(request, "home.html", {"site": SiteSettings.objects.first(), "songs": Song.objects.all(), "media_items": MediaItem.objects.all()[:8], "hero_slides": hero_slides()})
def booking(request):
    if request.method == "POST":
        BookingEnquiry.objects.create(name=request.POST.get("name", "").strip(), email=request.POST.get("email", "").strip(), phone=request.POST.get("phone", "").strip(), organisation=request.POST.get("organisation", "").strip(), event_date=request.POST.get("event_date") or None, event_location=request.POST.get("event_location", "").strip(), message=request.POST.get("message", "").strip())
        messages.success(request, "Thank you. Your booking enquiry has been received.")
        return redirect("booking")
    return render(request, "booking.html")
