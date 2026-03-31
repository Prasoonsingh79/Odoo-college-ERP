from odoo import models, fields, api

class Course(models.Model):
    _name = 'gf.course'
    _description = 'Course'

    name = fields.Char(string="Course Name", required=True)
    code = fields.Char(string="Course Code", required=True)
    duration = fields.Integer(string="Duration (Months)")
    fees = fields.Float(string="Course Fees")

    active = fields.Boolean(default=True)

    # Relation (One course → many students)
    student_ids = fields.One2many('gf.student', 'course_id', string="Students")