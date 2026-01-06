from odoo import models, fields

class GestionMateriel(models.Model):
    _name = 'gestion.materiel'
    _description = 'Gestion du Matériel'

    name = fields.Char(string='Désignation', required=True)
    type_materiel = fields.Selection([
        ('pc', 'Ordinateur'),
        ('ecran', 'Écran'),
        ('imprimante', 'Imprimante'),
        ('clavier', 'Clavier/Souris')
    ], string='Type', default='pc')
    date_achat = fields.Date(string='Date d’achat')
    etat = fields.Selection([
        ('neuf', 'Neuf'),
        ('usage', 'En usage'),
        ('panne', 'En panne')
    ], string='État', default='neuf')