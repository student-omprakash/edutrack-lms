from .models import Announcement

def announcements_processor(request):
    """
    Context processor to provide campus announcements to all pages
    for the top navbar notification bell.
    """
    if request.user.is_authenticated:
        recent = Announcement.objects.filter(is_active=True).order_by('-created_at')[:5]
        count = Announcement.objects.filter(is_active=True).count()
        return {
            'global_announcements': recent,
            'unread_announcements_count': count,
        }
    return {
        'global_announcements': [],
        'unread_announcements_count': 0,
    }
