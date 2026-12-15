from odoo import fields, models

class Customer(models.Model):
    _name = 'service.customer'
    _description = 'Customer'
    
    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone', required=True)
    email = fields.Char(string='Email', required=True)
    address = fields.Text(string='Address', required=True)
    vehicle_ids = fields.One2many('service.vehicle', 'customer_id', string='Vehicles',required=True)