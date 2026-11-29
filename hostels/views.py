from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from .models import Hostel, Room, HostelAllocation
from .forms import HostelApplicationForm


@login_required
def hostel_list(request):
    hostels = Hostel.objects.prefetch_related('rooms').all()
    
    my_allocation = None
    if request.user.is_student():
        my_allocation = HostelAllocation.objects.filter(
            student=request.user, status__in=['Allocated', 'Pending']
        ).select_related('room', 'room__hostel').first()
        
    return render(request, 'hostels/hostel_list.html', {
        'hostels': hostels,
        'my_allocation': my_allocation,
    })


@login_required
def apply_hostel(request, room_pk=None):
    if not request.user.is_student() and not request.user.is_staff:
        messages.error(request, 'Only students can apply for hostel rooms.')
        return redirect('hostels:hostel_list')
        
    # Check if user already has an active or pending allocation
    existing = HostelAllocation.objects.filter(student=request.user, status__in=['Pending', 'Allocated']).first()
    if existing:
        messages.info(request, f'You already have an {existing.get_status_display()} room ({existing.room}).')
        return redirect('hostels:my_hostel')
        
    initial_data = {}
    if room_pk:
        room = get_object_or_404(Room, pk=room_pk)
        initial_data['room'] = room
        
    if request.method == 'POST':
        form = HostelApplicationForm(request.POST)
        if form.is_valid():
            alloc = form.save(commit=False)
            alloc.student = request.user
            alloc.status = 'Pending'
            alloc.save()
            messages.success(request, f'Hostel application submitted for {alloc.room}. Awaiting warden approval!')
            return redirect('hostels:my_hostel')
    else:
        form = HostelApplicationForm(initial=initial_data)
        
    return render(request, 'hostels/apply_hostel.html', {
        'form': form,
    })


@login_required
def my_hostel(request):
    allocation = HostelAllocation.objects.filter(
        student=request.user, status__in=['Allocated', 'Pending']
    ).select_related('room', 'room__hostel').first()
    
    roommates = []
    if allocation and allocation.status == 'Allocated':
        # Find other students allocated to the same room
        other_allocs = HostelAllocation.objects.filter(
            room=allocation.room, status='Allocated'
        ).exclude(student=request.user).select_related('student')
        roommates = [a.student for a in other_allocs]
        
    history = HostelAllocation.objects.filter(student=request.user).order_by('-application_date')
    
    return render(request, 'hostels/my_hostel.html', {
        'allocation': allocation,
        'roommates': roommates,
        'history': history,
    })


@login_required
def manage_allocations(request):
    if not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'Access restricted to hostel wardens and administrative staff.')
        return redirect('hostels:hostel_list')
        
    status_filter = request.GET.get('status', '')
    allocations = HostelAllocation.objects.select_related('student', 'room', 'room__hostel').all()
    
    if status_filter:
        allocations = allocations.filter(status=status_filter)
        
    return render(request, 'hostels/manage_allocations.html', {
        'allocations': allocations,
        'status_filter': status_filter,
    })


@login_required
def update_allocation_status(request, pk, action):
    if not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'Unauthorized.')
        return redirect('hostels:hostel_list')
        
    alloc = get_object_or_404(HostelAllocation, pk=pk)
    
    if action == 'approve':
        if alloc.room.is_available():
            alloc.status = 'Allocated'
            alloc.allocated_date = timezone.now().date()
            alloc.room.current_occupancy += 1
            alloc.room.save()
            alloc.save()
            messages.success(request, f'Approved room {alloc.room.room_number} for {alloc.student.get_full_name() or alloc.student.username}.')
        else:
            messages.error(request, f'Cannot allocate: Room {alloc.room.room_number} is already at full capacity.')
    elif action == 'reject':
        alloc.status = 'Rejected'
        alloc.save()
        messages.warning(request, f'Application for {alloc.student.username} has been rejected.')
    elif action == 'vacate':
        if alloc.status == 'Allocated' and alloc.room.current_occupancy > 0:
            alloc.room.current_occupancy -= 1
            alloc.room.save()
        alloc.status = 'Vacated'
        alloc.save()
        messages.info(request, f'Room vacated for {alloc.student.username}.')
        
    return redirect('hostels:manage_allocations')


@login_required
def api_update_allocation_status(request, pk, action):
    if not request.user.is_teacher() and not request.user.is_staff:
        return JsonResponse({'success': False, 'message': 'Unauthorized'}, status=403)
        
    alloc = get_object_or_404(HostelAllocation, pk=pk)
    
    if action == 'approve':
        if alloc.room.is_available():
            alloc.status = 'Allocated'
            alloc.allocated_date = timezone.now().date()
            alloc.room.current_occupancy += 1
            alloc.room.save()
            alloc.save()
            return JsonResponse({'success': True, 'status': 'Allocated', 'vacancies': alloc.room.vacancies(), 'message': f'Approved room {alloc.room.room_number}.'})
        else:
            return JsonResponse({'success': False, 'message': 'Room is already at full capacity.'}, status=400)
    elif action == 'reject':
        alloc.status = 'Rejected'
        alloc.save()
        return JsonResponse({'success': True, 'status': 'Rejected', 'message': 'Application rejected.'})
    elif action == 'vacate':
        if alloc.status == 'Allocated' and alloc.room.current_occupancy > 0:
            alloc.room.current_occupancy -= 1
            alloc.room.save()
        alloc.status = 'Vacated'
        alloc.save()
        return JsonResponse({'success': True, 'status': 'Vacated', 'vacancies': alloc.room.vacancies(), 'message': 'Room vacated.'})
        
    return JsonResponse({'success': False, 'message': 'Invalid action'}, status=400)
