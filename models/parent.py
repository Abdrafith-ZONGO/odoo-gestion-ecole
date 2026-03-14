from odoo import models, fields, api

class Parent(models.Model):
    _name = 'gestion_ecole.parent'
    _description = 'Parent/Tuteur'
    _rec_name = 'nom_complet'

    nom = fields.Char(string='Nom', required=True)
    prenom = fields.Char(string='Prénom')
    telephone = fields.Char(string='Téléphone', required=True)
    email = fields.Char(string='Email')
    adresse = fields.Text(string='Adresse')
    nom_complet = fields.Char(string='Nom complet', compute='_compute_nom_complet', store=True)
    
    # Relation Many2many avec les élèves
    eleve_ids = fields.One2many('gestion_ecole.eleve','parent_id', string='Enfants')

    @api.depends('nom', 'prenom')
    def _compute_nom_complet(self):
        for record in self:
            if record.prenom and record.nom:
                record.nom_complet = f"{record.prenom} {record.nom}".strip()
            elif record.nom:
                record.nom_complet = record.nom
            else:
                record.nom_complet = ""