from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import FeeCategory, FeeInvoice, Payment
from .forms import FeeInvoiceForm, PaymentForm


@login_required
def fee_dashboard(request):
    user = request.user
    
    if user.is_teacher() or user.is_staff:
        # Instructor / Admin View
        all_invoices = FeeInvoice.objects.select_related('student', 'category').all()
        total_collected = sum(p.amount_paid for p in Payment.objects.all())
        total_billed = sum(inv.amount for inv in all_invoices)
        pending_dues = max(0, total_billed - total_collected)
        
        recent_payments = Payment.objects.select_related('student', 'invoice').order_by('-payment_date')[:10]
        
        return render(request, 'fees/fee_dashboard.html', {
            'is_manager': True,
            'invoices': all_invoices,
            'total_collected': total_collected,
            'total_billed': total_billed,
            'pending_dues': pending_dues,
            'recent_payments': recent_payments,
        })
    else:
        # Student View
        student_invoices = FeeInvoice.objects.filter(student=user).select_related('category').prefetch_related('payments')
        total_dues = sum(inv.remaining_due() for inv in student_invoices if inv.status != 'Paid')
        total_paid = sum(p.amount_paid for p in Payment.objects.filter(student=user))
        
        return render(request, 'fees/fee_dashboard.html', {
            'is_manager': False,
            'invoices': student_invoices,
            'total_dues': total_dues,
            'total_paid': total_paid,
        })


@login_required
def pay_fee(request, invoice_pk):
    invoice = get_object_or_404(FeeInvoice, pk=invoice_pk)
    
    if invoice.student != request.user and not request.user.is_staff:
        messages.error(request, 'Unauthorized to pay this invoice.')
        return redirect('fees:fee_dashboard')
        
    remaining = invoice.remaining_due()
    if remaining <= 0:
        messages.info(request, 'This invoice is already paid in full.')
        return redirect('fees:fee_dashboard')
        
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.invoice = invoice
            payment.student = request.user
            payment.save()
            
            # Update invoice status
            new_remaining = invoice.remaining_due()
            if new_remaining <= 0:
                invoice.status = 'Paid'
            else:
                invoice.status = 'Partial'
            invoice.save()
            
            messages.success(request, f'Payment of ₹{payment.amount_paid} received successfully! Transaction ID: {payment.transaction_id}')
            return redirect('fees:fee_receipt', payment_pk=payment.pk)
    else:
        form = PaymentForm(initial={'amount_paid': remaining})
        
    return render(request, 'fees/pay_fee.html', {
        'invoice': invoice,
        'form': form,
        'remaining': remaining,
    })


@login_required
def fee_receipt(request, payment_pk):
    payment = get_object_or_404(Payment, pk=payment_pk)
    if payment.student != request.user and not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'Access denied.')
        return redirect('fees:fee_dashboard')
        
    return render(request, 'fees/fee_receipt.html', {
        'payment': payment,
        'invoice': payment.invoice,
        'student': payment.student,
    })


@login_required
def create_invoice(request):
    if not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'Only administrative staff can issue fee invoices.')
        return redirect('fees:fee_dashboard')
        
    if request.method == 'POST':
        form = FeeInvoiceForm(request.POST)
        if form.is_valid():
            inv = form.save()
            messages.success(request, f'Invoice {inv.invoice_number} created for {inv.student.username}!')
            return redirect('fees:fee_dashboard')
    else:
        form = FeeInvoiceForm()
        
    return render(request, 'fees/create_invoice.html', {'form': form})


import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST

@login_required
@require_POST
def api_quick_pay(request, invoice_pk):
    """
    AJAX endpoint for instant digital fee payment simulation.
    Updates invoice status and returns receipt URL dynamically.
    """
    invoice = get_object_or_404(FeeInvoice, pk=invoice_pk)
    if invoice.student != request.user and not request.user.is_staff:
        return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=403)
        
    remaining = invoice.remaining_due()
    if remaining <= 0:
        return JsonResponse({'success': False, 'error': 'This invoice has already been settled.'}, status=400)
        
    try:
        data = json.loads(request.body.decode('utf-8')) if request.body else {}
    except Exception:
        data = {}
        
    payment_method = data.get('payment_method', 'Credit Card')
    
    payment = Payment.objects.create(
        invoice=invoice,
        student=request.user,
        amount_paid=remaining,
        payment_method=payment_method
    )
    
    invoice.status = 'Paid'
    invoice.save()
    
    return JsonResponse({
        'success': True,
        'message': f'Payment of ₹{payment.amount_paid} received successfully!',
        'transaction_id': payment.transaction_id,
        'payment_pk': payment.pk,
        'amount_paid': float(payment.amount_paid),
        'remaining_due': 0,
        'status': 'Paid',
    })

