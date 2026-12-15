from odoo import models, fields

class SampleWizard(models.TransientModel):
    _name = 'sample.wizard'
    _description = 'Sample Wizard'

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")

    def action_confirm(self):
        print("Name:", self.name)
        print("Age:", self.age)

        return {'type': 'ir.actions.act_window_close'}