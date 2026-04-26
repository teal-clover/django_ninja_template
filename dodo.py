from doit import task_params
from doit.tools import Interactive


def task_dev() -> dict:
    """Run the development server."""
    return {
        "actions": [Interactive("uvicorn config.asgi:application --reload")],
    }


def task_shell() -> dict:
    """Open the Django shell."""
    return {
        "actions": [Interactive("python manage.py shell")],
    }


@task_params([{"name": "fix", "long": "fix", "short": "f", "type": bool, "default": False}])
def task_format(*, fix: bool) -> dict:
    """Format code using ruff."""
    return {
        "actions": [
            "ruff check --select I --fix",
            Interactive(f"ruff check {'' if not fix else '--fix'} ./ninja_api"),
            "ruff format .",
        ],
    }
