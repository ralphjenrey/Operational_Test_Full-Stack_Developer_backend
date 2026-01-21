#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_manager.settings')
    try:
        from django.core.management import execute_from_command_line
        from decouple import config
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    # If running the runserver command, use PORT from .env
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        port = config('PORT', default='8000')
        # If no port argument is provided, add the port from .env
        if len(sys.argv) == 2:
            sys.argv.append(port)
    
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
