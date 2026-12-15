{
    'name': 'Inheritance Practice',
    'version': '1.0',
    'depends': ['base','sale_management','student_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/partner_views.xml',
        'views/partner_kanban.xml',
        'views/sales_views.xml',
        'views/doctor.xml',
        'views/stud.xml',
        'views/main_menu.xml',
        
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}