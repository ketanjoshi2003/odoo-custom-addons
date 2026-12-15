from odoo import models,fields,api 

class Genre(models.Model):
    _name = 'library.genre'
    _description = 'Genre of books'
    
    name = fields.Char(string="Genre Name",required=True)
    
    book_ids = fields.Many2many('library.book',string="Books")
    