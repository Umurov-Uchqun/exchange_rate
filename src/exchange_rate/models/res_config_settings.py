from odoo import models, fields, api


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    auto_currency_update = fields.Boolean(
        string="Dollar narxi avtomatik yangilanib tursinmi?",
        config_parameter='exchange_rate.auto_currency_update'
    )

