from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User
from courses.models import Course
from academics.models import Department, Program, Semester, Timetable
from hostels.models import Hostel, Room, HostelAllocation
from fees.models import FeeCategory, FeeInvoice, Payment

class ComprehensiveCampusTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = User.objects.create_user(username='t_user', password='pwd', role=User.TEACHER)
        self.student = User.objects.create_user(username='s_user', password='pwd', role=User.STUDENT)
        self.new_student = User.objects.create_user(username='s_new', password='pwd', role=User.STUDENT)
        self.course = Course.objects.create(title='C1', description='D', teacher=self.teacher)

        # Academics
        self.dept = Department.objects.create(name='CS', code='CS')
        self.prog = Program.objects.create(name='BTech', department=self.dept)
        self.sem = Semester.objects.create(program=self.prog, semester_number=1)
        self.timetable = Timetable.objects.create(
            course=self.course, day='Monday', start_time='09:00:00', end_time='10:30:00'
        )

        # Hostels
        self.hostel = Hostel.objects.create(name='H1', warden_name='Warden')
        self.room = Room.objects.create(hostel=self.hostel, room_number='101', capacity=2)
        self.alloc = HostelAllocation.objects.create(student=self.student, room=self.room, status='Allocated')

        # Fees
        self.cat = FeeCategory.objects.create(name='Tuition')
        self.inv = FeeInvoice.objects.create(student=self.student, title='Sem Fee', amount=10000, due_date='2026-12-31')
        self.pay = Payment.objects.create(invoice=self.inv, student=self.student, amount_paid=10000)

    def test_campus_modules_render(self):
        # Existing Student views
        self.client.login(username='s_user', password='pwd')
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:overview')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:timetable')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:attendance_report')).status_code, 200)
        self.assertEqual(self.client.get(reverse('hostels:hostel_list')).status_code, 200)
        self.assertEqual(self.client.get(reverse('hostels:my_hostel')).status_code, 200)
        # Already allocated student gets redirected to my_hostel
        self.assertEqual(self.client.get(reverse('hostels:apply_hostel')).status_code, 302)
        self.assertEqual(self.client.get(reverse('fees:fee_dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('fees:fee_receipt', args=[self.pay.pk])).status_code, 200)

        # New student applying for hostel
        self.client.login(username='s_new', password='pwd')
        self.assertEqual(self.client.get(reverse('hostels:apply_hostel')).status_code, 200)

        # Teacher views
        self.client.login(username='t_user', password='pwd')
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:attendance_report')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:mark_attendance', args=[self.course.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('hostels:manage_allocations')).status_code, 200)
        self.assertEqual(self.client.get(reverse('fees:fee_dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('fees:create_invoice')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:announcements_list')).status_code, 200)

    def test_announcements_flow(self):
        self.client.login(username='t_user', password='pwd')
        resp = self.client.post(reverse('academics:announcements_list'), data={
            'title': 'Test Notice',
            'content': 'Notice body test',
            'category': 'Academic',
            'priority': 'Urgent'
        })
        self.assertEqual(resp.status_code, 302)

        # Check student sees it
        self.client.login(username='s_user', password='pwd')
        resp = self.client.get(reverse('academics:announcements_list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Test Notice')
        self.assertTrue(len(resp.context['global_announcements']) > 0)

    def test_quick_pay_api(self):
        new_inv = FeeInvoice.objects.create(
            student=self.new_student, title='Lab Fee', amount=2500, due_date='2026-12-31'
        )
        self.client.login(username='s_new', password='pwd')
        resp = self.client.post(
            reverse('fees:api_quick_pay', args=[new_inv.pk]),
            data='{"payment_method": "UPI"}',
            content_type='application/json'
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['status'], 'Paid')
        new_inv.refresh_from_db()
        self.assertEqual(new_inv.status, 'Paid')
        self.assertEqual(new_inv.remaining_due(), 0)

