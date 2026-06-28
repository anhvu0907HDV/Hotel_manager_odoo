from odoo import fields, models

class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_hotel_guest = fields.Boolean(string = 'Hotel Guest')

    id_card_number = fields.Char(string='ID Card Number')
    id_card_full_name = fields.Char(string='Full Name on ID Card')
    id_card_date_of_birth = fields.Date(string='Date of Birth')
    id_card_address = fields.Text(string='Address on ID Card')
    guest_note = fields.Text(string='Hotel Guest Note')

    booking_ids = fields.One2many(
        'hotel.booking',
        'guest_id',
        string='Bookings'
    )