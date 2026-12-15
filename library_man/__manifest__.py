{
    "name": "Library Management",
    "version": "1.0",
    "summery": "Manage library books and issues",
    "depends": ["base"],
    "data": [
        'security/ir.model.access.csv',
        'views/book.xml',
        'views/author.xml',
        'views/genre.xml'
        ],
    "installable": True,
    "application": True,
    
}