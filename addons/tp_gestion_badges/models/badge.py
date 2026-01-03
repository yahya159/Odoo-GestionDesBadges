from odoo import api, fields, models
from odoo.exceptions import ValidationError


class TpBadge(models.Model):
    _name = "tp.badge"
    _description = "Badge"
    _order = "name"

    name = fields.Char(string="Nom du badge", required=True)
    code = fields.Char(string="Code", help="Code unique du badge (optionnel).")
    badge_type = fields.Selection(
        [
            ("bronze", "Bronze"),
            ("silver", "Silver"),
            ("gold", "Gold"),
            ("custom", "Custom"),
        ],
        string="Type",
        default="custom",
        required=True,
    )
    description = fields.Text(string="Description")
    active = fields.Boolean(default=True)
    validity_days = fields.Integer(
        string="Validité (jours)",
        default=0,
        help="0 = pas d’expiration automatique.",
    )
    image_128 = fields.Image(string="Image", max_width=128, max_height=128)

    assignment_count = fields.Integer(
        string="Attributions",
        compute="_compute_assignment_count",
    )

    _sql_constraints = [
        ("code_unique", "unique(code)", "Le code du badge doit être unique."),
    ]

    @api.constrains("validity_days")
    def _check_validity_days(self):
        for rec in self:
            if rec.validity_days < 0:
                raise ValidationError("La validité (jours) ne peut pas être négative.")

    def _compute_assignment_count(self):
        Assignment = self.env["tp.badge.assignment"]
        for rec in self:
            rec.assignment_count = Assignment.search_count([("badge_id", "=", rec.id)])

    def action_view_assignments(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "Attributions",
            "res_model": "tp.badge.assignment",
            "view_mode": "tree,form",
            "domain": [("badge_id", "=", self.id)],
            "context": {"default_badge_id": self.id},
        }
