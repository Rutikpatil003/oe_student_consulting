from odoo import models, fields, api, _


class StudentApplication(models.Model):
    _name = 'student.application'
    _description = 'Student Application'
    _rec_name = 'name'

    name = fields.Many2one('res.partner', string="Name")
    dob = fields.Date(string="Date of Birth")
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone")
    education_history = fields.Text(string="Education History")

    street = fields.Char(string="Street")
    street2 = fields.Char(string="Street 2")
    city = fields.Char(string="City")
    state_id = fields.Many2one('res.country.state', string="State")
    country_id = fields.Many2one('res.country', string="Country")
    zip = fields.Char(string="ZIP/Postal Code")

    preferred_country = fields.Many2one('res.country', string="Preferred Country")

    education_level = fields.Selection([
        ('graduation', 'Graduation'),
        ('masters', 'Masters')
    ], string="Education Level")

    education_stream = fields.Selection([
        ('engineering', 'Engineering'),
        ('management', 'Management'),
        ('other', 'Other')
    ], string="Specialization")

    english_test = fields.Selection([
        ('ielts', 'IELTS'),
        ('toefl', 'TOEFL'),
        ('gre', 'GRE'),
        ('other', 'Other')
    ], string="English Test")

    status = fields.Selection([
        ('new', 'New'),
        ('counselling', 'Counselling'),
        ('applied', 'Applied'),
        ('offer_received', 'Offer Received'),
        ('visa', 'Visa'),
        ('enrolled', 'Enrolled')
    ], string="Application Status", default='new')

    def action_open_counselling(self):
        return {
            'name': _('Student Counselling'),
            'type': 'ir.actions.act_window',
            'res_model': 'student.counselling',
            'view_mode': 'form',
            'view_id': self.env.ref('oe_student_consulting.view_student_counselling_form').id,
            'target': 'current',
            'context': {
                'default_student_name': self.name.name if self.name else '',
                'default_email': self.email,
                'default_phone': self.phone,
            }
        }
