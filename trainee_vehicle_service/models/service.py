from odoo import fields, models

class Service(models.Model):
    _name = 'service.service'
    _description = 'services'
    
    name = fields.Char(string='Name',required=True)
    service_code = fields.Char(string="Service Code",required=True)
    description = fields.Text(string="Description",required=True)
    service_charge = fields.Float(string="Service Charge",required=True)
    estimated_hours = fields.Float(string="Estimated Hours",required=True)
    active = fields.Boolean(string="Active",required=True)
    