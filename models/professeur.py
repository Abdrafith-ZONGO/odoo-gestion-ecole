from odoo import models, fields, api

class Professeur(models.Model):
    _name = 'gestion_ecole.professeur'
    _description = 'Professeur'
    _rec_name = 'nom_complet'
    _order = 'nom, prenom'

    nom = fields.Char(string='Nom', required=True)
    prenom = fields.Char(string='Prénom')
    telephone = fields.Char(string='Téléphone')
    email = fields.Char(string='Email')
    
    nom_complet = fields.Char(string='Nom complet', compute='_compute_nom_complet', store=True)
    
    @api.depends('nom', 'prenom')
    def _compute_nom_complet(self):
        for record in self:
            if record.prenom:
                record.nom_complet = f"{record.prenom} {record.nom}"
            else:
                record.nom_complet = record.nom