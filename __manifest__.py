{
    'name': 'Hotel Manager',
    'version': '1.0',
    'category': 'Hotel',
    'summary': 'Hotel management with Sales, Purchase, Inventory and Products',
    'depends': [
        'base',
        'contacts',
        'product',
        'sale',
        'purchase',
        'stock',
        'account',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/hotel_room_views.xml',
        'views/hotel_booking_views.xml',
        'views/hotel_guest_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
}
