# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Web',
    'category': 'Hidden',
    'version': '1.0',
    'description': """
Odoo Web core module.
========================

This module provides the core of the Odoo Web Client.
""",
    'depends': ['base'],
    'auto_install': True,
    'data': [
        'security/ir.model.access.csv',
        'security/web_security.xml',
        'data/ir_attachment.xml',
    ],
    'bootstrap': True,  # load translations for login screen,
    'author': 'Odoo S.A.',
    'license': 'LGPL-3',
}