from odoo import models, fields, api
import requests
from datetime import datetime



class ResCurrency(models.Model):
    _inherit = 'res.currency'

    def _update_currency_rates_from_cbu(self):
        auto_update = self.env['ir.config_parameter'].sudo().get_param(
            'exchange_rate.auto_currency_update',
            default='False'
        )

        if auto_update == 'False':
            return False

        response = requests.get('https://cbu.uz/uz/arkhiv-kursov-valyut/json/',timeout=15)
        response.raise_for_status()
        rates_data = response.json()

        today = fields.Date.today()

        for rate_info in rates_data:
            currency_code = rate_info.get('Ccy')
            rate_value = rate_info.get('Rate')

            if not currency_code or not rate_value:
                continue

            rate = float(rate_value)
            currency = self.search([('name', '=', currency_code)], limit=1)

            existing_rate = self.env['res.currency.rate'].search([
                ('currency_id', '=', currency.id),
                ('name', '=', today),
                ('company_id', '=', self.env.company.id)
            ], limit=1)

            odoo_rate = 1.0 / rate

            if existing_rate:
                existing_rate.write({'rate': odoo_rate})
            else:
                self.env['res.currency.rate'].create({
                    'currency_id': currency.id,
                    'name': today,
                    'rate': odoo_rate,
                    'company_id': self.env.company.id
                })

        @api.model
        def cron_update_currency_rates(self):
            """
            Cron job uchun wrapper metod
            Bu metod cron tomonidan chaqiriladi
            """
            return self._update_currency_rates_from_cbu()