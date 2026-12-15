from odoo import fields,models,api

class event(models.Model):
    _name = 'event.type'
    _description = 'Event'
    
    name = fields.Char(string='Event Name')
    code = fields.Char(string='Event Code')
    description = fields.Text(string='Description')
    charge = fields.Float(string='Event Charge')
    duration = fields.Float(string='Duration')
    active = fields.Boolean(string='Active')
    
    org_id = fields.One2many('event.organizer','event_ids')
    
    registration_ids = fields.One2many('event.registration','event_type')
    
    
    def action_open_sample_wizard(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Sample Wizard',
            'res_model': 'sample.wizard',
            'view_mode': 'form',
            'target': 'new',
        }