from odoo import fields, models, api

class stud(models.Model):
    _name='stud.stud'
    _inherits={'student.student':'student_id'}
    _description='Student info'
    
    extra = fields.Char(string='Extra Info')
    
    student_id = fields.Many2one('student.student',string='Student', required=True,ondelete='cascade')