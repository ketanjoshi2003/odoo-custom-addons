from odoo import fields,models,api

class sales(models.Model):
    _inherit = 'sale.order.line'
    
    total = fields.Integer(
        string='Total',
        compute='_total'
        )
    @api.depends('product_uom_qty', 'price_unit',)
    def _total(self):
        for rec in self:
            rec.total = rec.product_uom_qty * rec.price_unit