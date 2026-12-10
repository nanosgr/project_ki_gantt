from datetime import datetime, time

import pytz

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProjectTask(models.Model):
    _inherit = "project.task"

    gantt_date_start = fields.Datetime(
        string="Planned Start",
        copy=False,
        index=True,
        help="Start of the task in the Gantt view. The deadline is its end.",
    )

    @api.constrains("gantt_date_start", "date_deadline")
    def _check_gantt_dates(self):
        for task in self:
            if task.gantt_date_start and task.date_deadline and task.gantt_date_start > task.date_deadline:
                raise ValidationError(
                    _("The planned start of “%s” cannot be after its deadline.", task.display_name)
                )

    # ------------------------------------------------------------------
    # Extensiones del motor ki_gantt_view
    # ------------------------------------------------------------------
    @api.model
    def _ki_gantt_get_markers(self, records, start_dt, stop_dt, options):
        """Hitos de los proyectos visibles como marcadores verticales."""
        markers = super()._ki_gantt_get_markers(records, start_dt, stop_dt, options)
        projects = records.project_id.filtered("allow_milestones")
        if not projects:
            return markers
        tz = self._ki_gantt_user_tz()
        milestones = self.env["project.milestone"].search([
            ("project_id", "in", projects.ids),
            ("deadline", ">=", start_dt.date()),
            ("deadline", "<=", stop_dt.date()),
        ])
        for milestone in milestones:
            # Mediodía local del día del hito, en UTC como espera el cliente.
            local = tz.localize(datetime.combine(milestone.deadline, time(12, 0)))
            date = local.astimezone(pytz.utc).replace(tzinfo=None)
            if milestone.is_reached:
                color = "success"
            elif milestone.deadline < fields.Date.context_today(self):
                color = "danger"
            else:
                color = "info"
            markers.append({
                "date": fields.Datetime.to_string(date),
                "label": milestone.name,
                "color": color,
                "tooltip": "%s · %s" % (milestone.project_id.display_name, milestone.name),
            })
        return markers
