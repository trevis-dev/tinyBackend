# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Authentication via LDAP',
    'depends': ['base', 'base_setup'],
    #'description': < auto-loaded from README file
    'category': 'Hidden/Tools',
    'data': [
        'security/ir.model.access.csv',
    ],
    'external_dependencies': {
        'python': ['python-ldap'],
        'apt': {
            'python-ldap': 'python3-ldap',
        },
    },
    'author': 'Odoo S.A.',
    'license': 'LGPL-3',
}
