{
    'name': 'Student Consulting Management',
    'version': '1.0',
    'summary': 'Manage student applications, courses, and consulting workflow',
    'description': """
        This module allows you to manage students applying for courses abroad.
        - Track personal details, address, education history.
        - Preferred country & course selection.
        - English test tracking (IELTS, TOEFL, GRE, etc.)
        - Status bar to track application stages: New, Counselling, Applied, Offer Received, Visa, Enrolled.
        - Course management.
    """,
    'author': 'Rutik Patil',
    'category': 'Education',
    'depends': ['base', 'contacts','hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_view.xml',
        'views/student_counselling.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
