from odoo import fields, models

class Vehicle(models.Model):
    _name = 'service.vehicle'
    _description = 'Vehicle'

    name = fields.Char(string='Name', required=True)
    vehicle_number = fields.Char(string='Vehicle Number', required=True)
    brand = fields.Char(string='Brand', required=True)
    model = fields.Char(string='Model', required=True)
    vehicle_type = fields.Selection([
        ('car', 'Car'),
        ('bike', 'Bike'),
        ('truck', 'Truck'),
    ], string='Vehicle Type', required=True)
    customer_id = fields.Many2one('service.customer', string='Customer', required=True) 
    service_ids = fields.Many2many('service.service', string='Services')