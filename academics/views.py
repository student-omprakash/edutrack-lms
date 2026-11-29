from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from .models import Department, Program, Semester, Timetable, Attendance, StudentAcademicProfile
from courses.models import Course, Enrollment
from accounts.models import User


@login_required
def academics_overview(request):
    departments = Department.objects.prefetch_related('programs').all()
    programs = Program.objects.select_related('department').all()
    
    academic_profile = None
    if request.user.is_student():
        academic_profile = StudentAcademicProfile.objects.filter(student=request.user).select_related('department', 'program').first()
        
    return render(request, 'academics/overview.html', {
        'departments': departments,
        'programs': programs,
        'academic_profile': academic_profile,
    })


@login_required
def timetable_view(request):
    day_filter = request.GET.get('day', '')
    semester_id = request.GET.get('semester', '')
    
    slots = Timetable.objects.select_related('course', 'semester', 'instructor').all()
    if day_filter:
        slots = slots.filter(day=day_filter)
    if semester_id:
        slots = slots.filter(semester_id=semester_id)
        
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    semesters = Semester.objects.select_related('program').all()
    
    # Organize schedule by day
    schedule_by_day = {}
    for d in days:
        schedule_by_day[d] = slots.filter(day=d).order_by('start_time')
        
    return render(request, 'academics/timetable.html', {
        'schedule_by_day': schedule_by_day,
        'days': days,
        'semesters': semesters,
        'current_day': day_filter,
        'current_sem': semester_id,
    })


@login_required
def attendance_report(request):
    if request.user.is_teacher():
        # Teacher view of courses to take attendance for
        my_courses = Course.objects.filter(teacher=request.user)
        return render(request, 'academics/attendance_teacher_hub.html', {
            'courses': my_courses
        })
    else:
        # Student view of their own attendance stats
        user = request.user
        enrolled_courses = Enrollment.objects.filter(student=user).select_related('course')
        
        course_stats = []
        for enr in enrolled_courses:
            total_classes = Attendance.objects.filter(student=user, course=enr.course).count()
            present_classes = Attendance.objects.filter(student=user, course=enr.course, status__in=['Present', 'Late']).count()
            pct = round((present_classes / total_classes * 100), 1) if total_classes > 0 else 0
            
            recent_logs = Attendance.objects.filter(student=user, course=enr.course).order_by('-date')[:10]
            
            course_stats.append({
                'course': enr.course,
                'total': total_classes,
                'present': present_classes,
                'percentage': pct,
                'is_low': pct < 75 and total_classes > 0,
                'logs': recent_logs,
            })
            
        overall_total = Attendance.objects.filter(student=user).count()
        overall_present = Attendance.objects.filter(student=user, status__in=['Present', 'Late']).count()
        overall_pct = round((overall_present / overall_total * 100), 1) if overall_total > 0 else 0
        
        return render(request, 'academics/attendance_report.html', {
            'course_stats': course_stats,
            'overall_total': overall_total,
            'overall_present': overall_present,
            'overall_pct': overall_pct,
        })


@login_required
def mark_attendance(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)
    if course.teacher != request.user and not request.user.is_staff:
        messages.error(request, 'Only the course instructor can record attendance.')
        return redirect('academics:attendance_report')
        
    date_str = request.GET.get('date', timezone.now().strftime('%Y-%m-%d'))
    enrollments = Enrollment.objects.filter(course=course).select_related('student')
    
    if request.method == 'POST':
        selected_date = request.POST.get('attendance_date')
        for enr in enrollments:
            st_id = enr.student.pk
            status = request.POST.get(f'status_{st_id}', 'Present')
            remarks = request.POST.get(f'remarks_{st_id}', '')
            
            Attendance.objects.update_or_create(
                student=enr.student,
                course=course,
                date=selected_date,
                defaults={'status': status, 'remarks': remarks}
            )
            
        messages.success(request, f'Attendance saved for {course.title} on {selected_date}!')
        return redirect('academics:mark_attendance', course_pk=course.pk)
        
    # Get existing records for this date
    existing_records = {
        att.student_id: att
        for att in Attendance.objects.filter(course=course, date=date_str)
    }
    
    return render(request, 'academics/attendance_mark.html', {
        'course': course,
        'enrollments': enrollments,
        'selected_date': date_str,
        'existing_records': existing_records,
    })


@login_required
def api_mark_single_attendance(request):
    if not request.user.is_teacher() and not request.user.is_staff:
        return JsonResponse({'success': False, 'message': 'Permission denied.'}, status=403)
        
    if request.method == 'POST':
        import json
        try:
            data = json.loads(request.body)
            student_id = data.get('student_id')
            course_id = data.get('course_id')
            att_date = data.get('date')
            status = data.get('status', 'Present')
            remarks = data.get('remarks', '')
            
            student = get_object_or_404(User, pk=student_id)
            course = get_object_or_404(Course, pk=course_id)
            
            Attendance.objects.update_or_create(
                student=student,
                course=course,
                date=att_date,
                defaults={'status': status, 'remarks': remarks}
            )
            return JsonResponse({'success': True, 'student_id': student_id, 'status': status, 'date': att_date})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)
    return JsonResponse({'success': False}, status=405)


from .models import Announcement

@login_required
def announcements_list(request):
    category = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()
    
    announcements = Announcement.objects.filter(is_active=True).select_related('posted_by')
    if category:
        announcements = announcements.filter(category=category)
    if query:
        announcements = announcements.filter(title__icontains=query) | announcements.filter(content__icontains=query)
        
    categories = Announcement.CATEGORY_CHOICES
    
    if request.method == 'POST' and (request.user.is_teacher() or request.user.is_staff):
        title = request.POST.get('title')
        content = request.POST.get('content')
        cat = request.POST.get('category', 'General')
        priority = request.POST.get('priority', 'Normal')
        
        if title and content:
            Announcement.objects.create(
                title=title,
                content=content,
                category=cat,
                priority=priority,
                posted_by=request.user
            )
            messages.success(request, 'Campus Announcement published successfully!')
            return redirect('academics:announcements_list')
        else:
            messages.error(request, 'Title and details are required.')
            
    return render(request, 'academics/announcements.html', {
        'announcements': announcements,
        'categories': categories,
        'selected_category': category,
        'search_query': query,
    })

