from odoo import models, fields

class Course(models.Model):
    _name = 'gf.course'
    _description = 'Course'

    name = fields.Char(string="Course Name", required=True)
    code = fields.Char(string="Course Code")

    student_ids = fields.One2many('gf.student', 'course_id', string="Students")