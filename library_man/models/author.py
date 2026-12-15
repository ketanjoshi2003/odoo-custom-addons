from odoo import models, fields,api

class Author(models.Model):
    _name = 'library.author'
    _description = 'Library Author'
    
    name = fields.Char(string="Name",required=True)
    email = fields.Char(string="Email")
    biography = fields.Text(string="Biography")
    
    book_ids = fields.One2many('library.book','author_id',string="Books")
    