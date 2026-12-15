from odoo import fields, models,api
 
 
class contact(models.Model):
    _name='contact.info'
    _description='Contact Info'
    
    name = fields.Char(string='Name')
    no = fields.Integer(string='Contact')
    