{
    'name': 'Event Manager',
    'version': '1.0',
    'summary': 'Event Management',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/menus.xml',
        'views/event.xml',
        'views/organizer.xml',
        'views/registration.xml',
        'views/partner.xml',
        'wizard/sample_wizard_views.xml',
    ],
    'demo': [
        'demo/event_demo.xml',
    ],
    'installable': True,
    'application': True,
}
