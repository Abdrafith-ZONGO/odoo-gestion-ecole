# models/finance.py
from odoo import models, fields

class GestionEcoleFinance(models.Model):
    _name = 'gestion_ecole.finance'
    _description = 'Finance'
    
    name = fields.Char(string='Description', required=True)
    montant = fields.Float(string='Montant')
    date_transaction = fields.Date(string='Date de transaction')
    type_transaction = fields.Selection([
        ('recette', 'Recette'),
        ('depense', 'Dépense')
    ], string='Type de transaction')
    statut = fields.Selection([
        ('draft', 'Brouillon'),
        ('valide', 'Validé'),
        ('annule', 'Annulé')
    ], string='Statut', default='draft')