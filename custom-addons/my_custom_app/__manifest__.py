{
    'name': 'My Custom App',
    'version': '1.0.0',
    'summary': 'Custom Odoo application for managing tasks',
    'description': '''
        This is a custom Odoo application that demonstrates:
        - Custom models and views
        - Menu structure
        - Basic CRUD operations
        - Security rules
    ''',
    'author': 'Your Name',
    'website': 'https://www.yourwebsite.com',
    'category': 'Productivity',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/my_task_views.xml',
        'views/menu.xml',
    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}