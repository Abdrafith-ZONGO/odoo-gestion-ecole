from odoo import models, fields, api

class Classe(models.Model):
    _name = 'gestion_ecole.classe'
    _description = 'Classe'
    _order = 'name'

    name = fields.Char(string='Nom de la classe', required=True)