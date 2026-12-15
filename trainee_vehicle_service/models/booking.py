from odoo import fields, models, api

class Booking(models.Model):
    _name = 'service.booking'
    _description = 'Booking'
    
    name = fields.Char(string="Name",required=True)
    booking_date = fields.Date(string="Date",required=True)
    customer_id = fields.Many2one('service.customer',string="Customer",required=True)
    customer_name = fields.Char(string="Customer Name",related='customer_id.name')
    customer_phone = fields.Char(string="Customer Phone",required=True)
    customer_email = fields.Char(string="Customer Email",required=True)
    vehicle_id = fields.Many2one('service.vehicle',string="Vehicle",required=True)
    vehicle_brand = fields.Char(string="Brand",required=True)
    vehicle_model = fields.Char(string="Model",required=True)
    
    service_type_ids = fields.Many2many('service.service','service_type_ids',string="Service Type",required=True)
    service_charge = fields.Float(
        string="Service Charge",
        compute="_compute_service_charge",
        store=True 
        )
    labor_charge = fields.Float(string="Labor Charge",required=True)
    parts_charge = fields.Float(string="Parts Charge",required=True)
    discount_percentage = fields.Float(string="Discount Percentage",required=True)
    discount_amount = fields.Float(
        string="Discount Charge",
        compute="_compute_discount_amount",
        )
    @api.depends('total_amount', 'discount_percentage')
    def _compute_discount_amount(self):
        for record in self:
            record.discount_amount = record.total_amount * (record.discount_percentage / 100)
    
    total_amount = fields.Float(
        string="Total Amount",
        compute="_compute_total_amount",
        )
    @api.depends('service_charge', 'labor_charge', 'parts_charge')
    def _compute_total_amount(self):
        for record in self:
            record.total_amount = record.service_charge + record.labor_charge + record.parts_charge

    final_amount = fields.Float(
        string="Final Amount",
        compute="_compute_final_amount",
        )
    @api.depends('total_amount', 'discount_amount')
    def _compute_final_amount(self):
        for record in self:
            record.final_amount = record.total_amount - record.discount_amount

    notes = fields.Text(string="Notes",required=True)
    
    
    @api.onchange('customer_id')
    def _onchange_customer_id(self):
        if self.customer_id:
            self.customer_phone = self.customer_id.phone
            self.customer_email = self.customer_id.email
        else:
            self.customer_phone = ''
            self.customer_email = ''
            
    @api.onchange('vehicle_id')
    def _onchange_vehicle(self):
        if self.vehicle_id:
            self.vehicle_brand = self.vehicle_id.brand
            self.vehicle_model = self.vehicle_id.model
        else:
            self.vehicle_brand = ''
            self.vehicle_model = ''
            
    @api.depends('service_type_ids.service_charge')
    def _compute_service_charge(self):
       for rec in self:
           rec.service_charge = sum(rec.service_type_ids.mapped('service_charge'))