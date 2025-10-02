from odoo import models, fields


class StudentCounselling(models.Model):
    _name = 'student.counselling'
    _description = 'Student Counselling'
    _rec_name = 'student_name'

    # Student info (manual entry)
    student_name = fields.Char(string="Student", required=True)
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone")

    # Counselling details
    counselling_schedule_date = fields.Datetime('Counselling Schedule')
    counselling_by = fields.Many2one('hr.employee', string="Counsellor")
    counselling_type = fields.Selection([
        ('career_guidance', 'Career Guidance'),
        ('admission', 'Admission Guidance'),
        ('visa', 'Visa Guidance'),
        ('other', 'Other')
    ], string="Counselling Type", default='career_guidance')
    remarks = fields.Text('Remarks / Notes')

    # Status
    status = fields.Selection([
        ('new', 'New'),
        ('scheduled', 'Scheduled'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string="Status", default='new')
