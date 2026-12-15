from odoo import fields, models


# CHANGE ME: rename the class and the _name (the model's technical name).
class DemoItem(models.Model):
    _name = 'demo.item'
    _description = 'Demo Item'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    active = fields.Boolean(string='Active', default=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('done', 'Done'),
    ], string='Status', default='draft')
