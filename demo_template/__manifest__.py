{
    # ------------------------------------------------------------------
    # CHANGE ME: rename the module, adjust summary/author/dependencies.
    # The folder name must match the module's technical name.
    # ------------------------------------------------------------------
    'name': 'Demo Template',
    'version': '1.0',
    'summary': 'Reusable starter module - copy, rename, and tweak',
    'description': 'Minimal working Odoo 19 module: model, list/form/search views, menu, and access rights.',
    'author': 'Ketan',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'views/menus.xml',
        'views/demo_item_views.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
