from odoo import fields , models, api

class doctor(models.Model):
    _name='hospital.doctor'
    _inherit='contact.info'
    _description='Hospital Doctor'
    
    doctor_id = fields.Char(string="Doctor", required=True)
    specialization = fields.Char(string="Specialization", required=True)    