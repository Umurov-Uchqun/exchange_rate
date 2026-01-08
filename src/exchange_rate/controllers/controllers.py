# -*- coding: utf-8 -*-
# from odoo import http


# class ExchangeRate(http.Controller):
#     @http.route('/exchange_rate/exchange_rate', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/exchange_rate/exchange_rate/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('exchange_rate.listing', {
#             'root': '/exchange_rate/exchange_rate',
#             'objects': http.request.env['exchange_rate.exchange_rate'].search([]),
#         })

#     @http.route('/exchange_rate/exchange_rate/objects/<model("exchange_rate.exchange_rate"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('exchange_rate.object', {
#             'object': obj
#         })

