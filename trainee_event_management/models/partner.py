from odoo import fields, models

class partner(models.Model):
    _inherit = 'res.partner'
    _description = 'Partner'
    
    is_event_customer = fields.Boolean(string="Is Event Customer" )
    customer_code = fields.Char(string="Customer Code")
    