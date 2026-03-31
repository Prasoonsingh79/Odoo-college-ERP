from odoo import models, fields, api
from datetime import date

class Student(models.Model):
    _name = 'gf.student'
    _description = 'Student'
    _rec_name = 'name'

    name = fields.Char(string="Student Name", required=True)
    roll_no = fields.Char(string="Roll Number", required=True)
    admission_no = fields.Integer(string="Admission Number", required=True)

    father_name = fields.Char(string="Father Name")
    mother_name = fields.Char(string="Mother Name")

    dob = fields.Date(string="Date of Birth")
    age = fields.Integer(string="Age", compute="_compute_age", store=True)

    gender = fields.Selection(
        [('male', 'Male'), ('female', 'Female'), ('other', 'Other')],
        string="Gender"
    )

    address = fields.Text(string="Address")
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone")

    course_id = fields.Many2one('gf.course', string="Course")
    join_date = fields.Date(string="Joining Date", default=fields.Date.today)

    active = fields.Boolean(default=True)
    image = fields.Binary(string="Student Image")

    @api.depends('dob')
    def _compute_age(self):
        for rec in self:
            if rec.dob:
                today = date.today()
                rec.age = today.year - rec.dob.year - (
                    (today.month, today.day) < (rec.dob.month, rec.dob.day)
                )
            else:
                rec.age = 0