from odoo import fields, models


class DemoItem(models.Model):
    _name = 'event.organizer'
    _description = 'Organizer'

    name = fields.Char(string='Organizer Name')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    experience = fields.Integer(string='Experience')
    active = fields.Boolean(string='Active')
    
    event_ids = fields.Many2one('event.type', string='Specialization')
    registration_ids = fields.Many2many('event.registration', string='Registrations')
