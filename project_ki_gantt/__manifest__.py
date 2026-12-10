{
    "name": "Project Gantt (Kalvyai engine)",
    "summary": "Vista Gantt de tareas y proyectos sobre el motor ki_gantt_view",
    "version": "19.0.1.0.0",
    "category": "Services/Project",
    "author": "Vikingo Software",
    "license": "LGPL-3",
    "depends": ["project", "ki_gantt_view"],
    "data": [
        "views/project_task_views.xml",
        "views/project_project_views.xml",
        "data/ki_gantt_actions.xml",
    ],
    "post_init_hook": "post_init_hook",
    "uninstall_hook": "uninstall_hook",
    "installable": True,
    "application": False,
}
