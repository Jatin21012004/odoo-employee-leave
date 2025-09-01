{
    'name': 'Employee Leave Management',
    'version': '1.0',
    'category': 'Human Resources',
    'summary': 'Simple Leave Management System',
    'description': 'Employees can apply leave, managers can approve/reject.',
    'author': 'Your Name',
    'depends': ['base', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/leave_request_views.xml',
    ],
    'installable': True,
    'application': True,
}
