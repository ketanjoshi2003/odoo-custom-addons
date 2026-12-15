from odoo import fields, models

class book(models.Model):
    _inherit = 'library.book'
    _description = 'book'
    
    extra = fields.Text(string='Extra')