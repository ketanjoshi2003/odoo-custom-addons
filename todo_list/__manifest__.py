{
    'name': 'Todo List',
    'version': '1.0',
    'summary': 'A simple todo list application',
    'description': 'This module allows users to create and manage their tasks in a simple todo list.',
    'author': 'Ketan',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'views/todo_list_views.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': True,
}