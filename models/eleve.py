from odoo import models, fields, api

class Eleve(models.Model):
    _name = 'gestion_ecole.eleve'
    _description = 'Élève'
    _rec_name = 'nom_complet'
    _order = 'classe_id, nom, prenom'

    nom = fields.Char(string='Nom', required=True)
    prenom = fields.Char(string='Prénom', required=True)
    date_naissance = fields.Date(string='Date de naissance')
    lieu_naissance = fields.Char(string='Lieu de naissance')
    genre = fields.Selection([
        ('masculin', 'Masculin'),
        ('feminin', 'Féminin'),
    ], string='Genre')
    nationalite = fields.Char(string='Nationalité')

    matricule = fields.Char(string='Matricule', readonly=True, default='')
    classe_id = fields.Many2one('gestion_ecole.classe', string='Classe')
    date_inscription = fields.Date(string="Date d'inscription", default=fields.Date.today)

    parent_id = fields.Many2one('gestion_ecole.parent', string='Parent/Tuteur')

    nom_complet = fields.Char(string='Nom complet', compute='_compute_nom_complet', store=True)

    @api.depends('nom', 'prenom')
    def _compute_nom_complet(self):
        for record in self:
            if record.prenom and record.nom:
                record.nom_complet = f"{record.prenom} {record.nom}".strip()
            elif record.nom:
                record.nom_complet = record.nom
            else:
                record.nom_complet = ""

    @api.model_create_multi
    def create(self, vals_list):
        """Génère automatiquement le matricule"""
        for vals in vals_list:
            if not vals.get('matricule'):
                vals['matricule'] = self.env['ir.sequence'].next_by_code('gestion_ecole.eleve')
        return super().create(vals_list)

