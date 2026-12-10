import math
from datetime import timedelta

from odoo.addons.ki_gantt_view import strip_gantt_view_mode

from . import models

GANTT_MODELS = ["project.task", "project.project"]
HOURS_PER_DAY = 8.0


def post_init_hook(env):
    """Da un inicio planificado a las tareas existentes que tienen fecha límite.

    Inicio = fecha límite - duración, con la duración en días calculada a
    partir de las horas asignadas (8 h por día, mínimo 1 día). Así las tareas
    ya cargadas aparecen en el Gantt en lugar de quedar en "To plan".
    """
    tasks = env["project.task"].with_context(active_test=False).search(
        [("date_deadline", "!=", False), ("gantt_date_start", "=", False)]
    )
    for task in tasks:
        days = max(1, math.ceil((task.allocated_hours or 0.0) / HOURS_PER_DAY))
        task.gantt_date_start = task.date_deadline - timedelta(days=days)


def uninstall_hook(env):
    # Sin esto, las acciones de Proyecto quedarían con "ki_gantt" en view_mode.
    strip_gantt_view_mode(env, res_models=GANTT_MODELS)
    env["ir.ui.view"].with_context(active_test=False).search(
        [("type", "=", "ki_gantt"), ("model", "in", GANTT_MODELS)]
    ).unlink()
