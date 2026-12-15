from odoo import fields,models,api
# Exercise 1 & 2:
# Extend res.partner in place (_inherit alone) with a loyalty_points field,
# then override create() with @api.model_create_multi and super().
class specialPartner(models.Model):
    _inherit='res.partner'
    
    loyalty_points = fields.Integer(string='Loyality Points')
    

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for rec in records:
            if rec.loyalty_points == 0:
                rec.loyalty_points = 10
        return records