{
    'name': 'GF School',
    'version': '1.0',
    'summary': 'School Management System',
    'author': 'Prasoon',
    'category': 'Education',
    'license': 'LGPL-3',
    'sequence': 1,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',   # 👈 IMPORTANT
        'views/student_views.xml',
        'views/course_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
}