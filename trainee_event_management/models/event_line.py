from odoo import fields,models,api

class event_line(models.Model):
    _name = 'event.registration.line'
    _description = 'Event Line'
    
    event_item = fields.Many2one('event.type', string='Event Item')
    description = fields.Text(string='Description')
    quantity = fields.Integer(string='Quantity')
    unit_price = fields.Float(string='Unit Price')
    subtotal = fields.Float(string='Subtotal',compute='_compute_subtotal', store=True)
    registration_id = fields.Many2one('event.registration', string='Registration')
    
    @api.depends('quantity', 'unit_price')
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = rec.quantity * rec.unit_price
            
    
    @api.onchange('event_item')
    def _onchange_event_item(self):
        if self.event_item:
            self.unit_price = self.event_item.charge
            self.description = self.event_item.description  