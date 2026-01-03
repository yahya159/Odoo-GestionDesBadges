from odoo import api, fields, models
from odoo.exceptions import ValidationError


class TpBadgeAssignment(models.Model):
    _name = "tp.badge.assignment"
    _description = "Attribution de badge"
    _order = "date_assigned desc, id desc"

    badge_id = fields.Many2one(
        "tp.badge",
        string="Badge",
        required=True,
        ondelete="cascade",
    )
    partner_id = fields.Many2one(
        "res.partner",
        string="Bénéficiaire",
        required=True,
        help="Personne / contact qui reçoit le badge.",
    )
    assigned_by = fields.Many2one(
        "res.users",
        string="Attribué par",
        default=lambda self: self.env.user,
        required=True,
    )
    date_assigned = fields.Date(string="Date d’attribution", default=fields.Date.context_today)
    date_expire = fields.Date(string="Date d’expiration")
    state = fields.Selection(
        [
            ("draft", "Brouillon"),
            ("active", "Actif"),
            ("expired", "Expiré"),
            ("revoked", "Révoqué"),
        ],
        string="Statut",
        default="draft",
        required=True,
    )
    note = fields.Text(string="Note")

    _sql_constraints = [
        (
            "uniq_active_badge_partner",
            "unique(badge_id, partner_id, state)",
            "Une attribution identique existe déjà pour ce badge, ce contact et ce statut.",
        ),
    ]

    @api.onchange("badge_id", "date_assigned")
    def _onchange_badge_or_date(self):
        """Si le badge a une validité > 0, proposer une date d’expiration automatiquement."""
        for rec in self:
            if rec.badge_id and rec.date_assigned and rec.badge_id.validity_days > 0:
                rec.date_expire = fields.Date.add(rec.date_assigned, days=rec.badge_id.validity_days)

    @api.constrains("date_expire", "date_assigned")
    def _check_dates(self):
        for rec in self:
            if rec.date_expire and rec.date_assigned and rec.date_expire < rec.date_assigned:
                raise ValidationError("La date d’expiration ne peut pas être avant la date d’attribution.")

    def action_activate(self):
        for rec in self:
            rec.state = "active"

    def action_revoke(self):
        for rec in self:
            rec.state = "revoked"

    def action_set_expired(self):
        for rec in self:
            rec.state = "expired"
