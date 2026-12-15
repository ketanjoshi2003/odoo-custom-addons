from odoo import fields, models,api
from odoo.exceptions import UserError

class registration(models.Model):
    _name = 'event.registration'
    _description = 'Registration'
    _rec_name = 'reg_num'
    
    reg_num = fields.Char(string='Registration Number')
    is_event_customer = fields.Many2one('res.partner',string='Customer')
    event_type = fields.Many2one('event.type',string='Event Type')
    date = fields.Date(string='Event Date')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    event_charge = fields.Float(related='event_type.charge', string='Event Charge')
    quantity = fields.Integer(string='Quantity')
    total_ammount = fields.Float(string='Total Ammount', compute='_total_ammount', store=True)
    duration = fields.Float(related = 'event_type.duration', string='Duration')
    organizers = fields.Many2many('event.organizer',string='Organizers')
    confirmation_note = fields.Text(string='Confirmation Note')
    completion_note = fields.Text(string='Completion Note')
    notes = fields.Text(string='Notes')
    status = fields.Selection([
        ('draft','Draft'),
        ('confirmed','Confirmed'),
        ('in_progress','In Progress'),
        ('done','Done'),
        ('cancelled','Cancelled'),
        ],default='draft', string='Status')
    
    event_line_ids = fields.One2many('event.registration.line','registration_id',string='Event Lines')
    
    @api.depends('event_line_ids.subtotal')
    def _total_ammount(self):
        for rec in self:
            rec.total_ammount = sum(rec.event_line_ids.mapped('subtotal'))

    @api.onchange('customer')
    def _onchange_customer(self):
        if self.customer:
            self.phone = self.customer.phone
            self.email = self.customer.email
            
    @api.onchange('event_type')
    def _onchange_event_type(self):
        if self.event_type:
            self.event_charge = self.event_type.charge
            self.duration = self.event_type.duration
    
    
    def action_confirm(self):
        self.status = 'confirmed'
    
    def action_start_event(self):
        self.status = 'in_progress'
    
    def action_complete(self):
        self.status = 'done'

    def action_cancelled(self):
        self.status = 'cancelled'
    
    def action_reset(self):
        self.status = 'draft'
        
        
    
    
    def write(self, vals):
        if vals.get('status') == 'confirmed':
            vals['confirmation_note'] = 'Registration Confirmed.'
        
        elif vals.get('status') == 'done':
            vals['completion_note'] = 'Event Comlpeted Successfully.'      
        
        return super().write(vals)


    def unlink(self):
        for rec in self:
            if rec.status != 'draft' and rec.status != 'cancelled':
                raise UserError('You can only delete draft registrations.')
        return super().unlink()
    
    # @api.depends()
    # def _compute_display_name(self):
    #     for rec in self:
    #         rec.display_name = rec.reg_num or 'New Registration'
    
    
    event_line_count = fields.Integer(
    string="Event Lines",
    compute="_compute_event_line_count"
    )

    @api.depends('event_line_ids')
    def _compute_event_line_count(self):
        for rec in self:
            rec.event_line_count = len(rec.event_line_ids)
            
    
    def action_view_event_lines(self):

        return {
            'type': 'ir.actions.act_window',
            'name': 'Event Lines',
            'res_model': 'event.registration.line',
            'view_mode': 'list,form',
            'domain': [
                ('registration_id', '=', self.id)
            ],
            'context': {
                'default_registration_id': self.id
            }
        }