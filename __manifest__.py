{
    'name': 'Gestion du Materiel',
    'version': '1.0',
    'author': 'Yousra',
    'category': 'Inventory',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/materiel_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}