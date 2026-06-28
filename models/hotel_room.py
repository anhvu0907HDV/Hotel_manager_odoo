from openpyxl.descriptors import Min

from odoo import models, fields

class HotelRoom(models.Model):
    _name = 'hotel.room'
    _description = 'Hotel Room'

    name = fields.Char(required=True)
    room_number = fields.Char(required=True)

    floor = fields.Integer()

    room_type = fields.Selection([
        ('single', 'Single'),
        ('double', 'Double'),
    ], required=True)

    daily_price = fields.Float(
        string='Daily Price',
        required=True
    )

    overnight_price = fields.Float(
        string='Overnight Price',
        required=True
    )

    first_hour_price = fields.Float(
        string='First Hour Price',
        default=80000
    )

    next_hour_price = fields.Float(
        string='Next Hour Price',
        default=10000
    )

    state = fields.Selection([
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Maintenance'),
    ], default='available')

    booking_ids = fields.One2many(
        'hotel.booking',
        'room_id',
        string='Bookings'
    )