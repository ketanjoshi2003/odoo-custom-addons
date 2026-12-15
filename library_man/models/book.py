from odoo import models, fields,api

class Book(models.Model):
    _name='library.book'
    _description='Library Book'
    
    name = fields.Char(string="Book Name", required = True)
    price = fields.Float(string = "Price")
    publication_date = fields.Date(string="Publication Date")
    img = fields.Binary(string="Image")
    
    author_id = fields.Many2one('library.author',string="Author")   
    
    genre_ids = fields.Many2many('library.genre',string="Genres")
    
    discount = fields.Float(string="Discount")
    discount_price = fields.Float(
        string="Discount Price",
        compute="_discount",
        )
    @api.depends('price','discount')
    def _discount(self):
        for rec in self:
            discount_amount = rec.price * rec.discount/100
            rec.discount_price = rec.price - discount_amount
            