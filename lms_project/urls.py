from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),
    path('accounts/', include('accounts.urls')),
    path('courses/', include('courses.urls')),
    path('assignments/', include('assignments.urls')),
    path('quizzes/', include('quizzes.urls')),
    path('academics/', include('academics.urls')),
    path('hostels/', include('hostels.urls')),
    path('fees/', include('fees.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
