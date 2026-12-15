from odoo import fields, models, api

class TodoList(models.Model):
    _name = 'todo.list'
    _description = 'Todo List'

    name = fields.Char(string='Task', required=True)
    status = fields.Boolean(
        string='Completed',
        default=False,
    )
    due_date = fields.Date(
        string='Due Date',
        default=fields.Date.today
        )
    
    progress =  fields.Float(
        string='Overall Progress',
        compute='_compute_progress',
        help='Percentage of all tasks that are completed.',
        
    )
    completed_count = fields.Integer(
        string='Completed Tasks',
        help='Percentage of all tasks that are completed.',
        compute='_compute_progress'
    )
    total_count = fields.Integer(
        string='Total Tasks',
        compute='_compute_progress',
    )
    
    @api.depends('status')
    def _compute_progress(self):
        total = self.search_count([])
        completed = self.search_count([('status', '=', True)])
        progress = (completed / total * 100.0) if total else 0.0
        for task in self:
            task.progress = progress
            task.completed_count = completed
            task.total_count = total
    
