from odoo import models, fields, api

class Book(models.Model):
    _name = 'gf.book'
    _description = 'Book'

    roll_no = fields.Char(string="Roll No", required=True)
    father_name = fields.Char(string="Father Name", required=True)
    mother_name = fields.Char(string="Mother Name", required=True)
    dob = fields.Date(string="Birth Date", required=True)

    gender = fields.Selection(
        [("male", "Male"), ("female", "Female"), ("other", "Other")],
        string="Gender"
    )

    active = fields.Boolean(default=True)
    address = fields.Char(string="Address", required=True)
    admission_no = fields.Integer(string="Admission Number", required=True)

    course_id = fields.Many2one('gf.course', string="Course", required=True)