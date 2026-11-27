from django.shortcuts import render
from students.models import Student
from courses.models import Course
from enrollments.models import Enrollment


def home(request):
    """Dashboard using live database totals and existing role descriptions."""
    # Keep the original role overview, but never render demo passwords on a public page.
    test_accounts = [
        {
            'role_title': 'អ្នកគ្រប់គ្រងប្រព័ន្ធ (Admin / Superuser)',
            'badge': 'Superuser & Staff',
            'icon': '👑',
            'description': 'សិទ្ធិខ្ពស់បំផុតក្នុងប្រព័ន្ធ អាចចូលផ្ទាំងគ្រប់គ្រង Django Admin Panel និងគ្រប់គ្រងទិន្នន័យទាំងអស់។',
            'scope': [
                'ចូលប្រើ Django Admin Panel (/admin/)',
                'បង្កើត កែប្រែ និងលុបនិស្សិតទាំងអស់',
                'គ្រប់គ្រងវគ្គសិក្សា និងការចុះឈ្មោះពេញលេញ',
            ],
            'login_url': '/admin/',
            'button_text': 'ចូលគ្រប់គ្រង (Admin)',
        },
        {
            'role_title': 'សាស្ត្រាចារ្យ (Faculty / Teacher)',
            'badge': 'Faculty / Staff',
            'icon': '👨‍🏫',
            'description': 'សិទ្ធិជាគ្រូបង្រៀន/បុគ្គលិក អាចមើលបញ្ជីសិស្សទាំងអស់ គ្រប់គ្រងវគ្គសិក្សា និងដាក់ពិន្ទុ Grade។',
            'scope': [
                'មើលបញ្ជីឈ្មោះនិស្សិតទូទាំងសាកលវិទ្យាល័យ',
                'គ្រប់គ្រងវគ្គសិក្សា និងកែប្រែការចុះឈ្មោះ',
                'ដាក់ពិន្ទុ (Add Grades) និងលុប/កែប្រែទិន្នន័យ',
            ],
            'login_url': '/login/',
            'button_text': 'ចូលជាគ្រូ (Teacher)',
        },
        {
            'role_title': 'និស្សិត (Regular Student)',
            'badge': 'Student access',
            'icon': '🎓',
            'description': 'សិទ្ធិជានិស្សិតធម្មតា មើលនិងកែប្រែបានតែប្រវត្តិរូបផ្ទាល់ខ្លួន មិនអាចមើល កែប្រែ ឬលុបអ្នកដទៃឡើយ។',
            'scope': [
                'មើល និងកែប្រែបានតែប្រវត្តិរូបផ្ទាល់ខ្លួន',
                'មើល Transcript និងលទ្ធផលសិក្សាផ្ទាល់ខ្លួន',
                'ត្រូវបានរារាំងមិនឱ្យចូលប្រើទិន្នន័យអ្នកដទៃ (403)',
            ],
            'login_url': '/login/',
            'button_text': 'ចូលជានិស្សិត (Student)',
        },
    ]

    context = {
        'total_students': Student.objects.count(),
        'total_courses': Course.objects.count(),
        'total_enrollments': Enrollment.objects.count(),
        'active_students': Student.objects.filter(is_active=True).count(),
        'active_courses': Course.objects.filter(status='ACTIVE').count(),
        'test_accounts': test_accounts,
    }
    return render(request, 'home.html', context)
