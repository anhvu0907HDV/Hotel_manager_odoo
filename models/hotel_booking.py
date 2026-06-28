from math import trunc

from odoo import models, fields


class HotelBooking(models.Model):
    _name = 'hotel.booking'
    _description = 'Hotel Booking'

    name = fields.Char(default='New Booking', required=True)
    guest_id = fields.Many2one(
        'res.partner',
        string='Guest',
        required=True,
        domain=[('is_hotel_guest', '=', True)],
    )
    room_id = fields.Many2one('hotel.room', string='Room', required=True)

    rent_type = fields.Selection([
        ('day', 'Full Day'),
        ('overnight', 'Overnight'),
        ('hourly', 'Hourly'),
    ], string='Rent Type', required=True, default='hourly')
    hour_count = fields.Integer(string='Hours', default=1)

    price_unit = fields.Float(string='Price', compute='_compute_amount', store=True)
    amount_total = fields.Float(string='Total Amount', compute='_compute_amount', store=True)

    checkin_date = fields.Date(required=True)
    checkout_date = fields.Date(required=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled'),
    ], default='draft', required=True)
