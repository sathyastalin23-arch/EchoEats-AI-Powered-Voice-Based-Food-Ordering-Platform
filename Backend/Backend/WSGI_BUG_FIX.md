# WSGI Bug Fix

## Bug

The original `wsgi.py` relied on the server process being started with the
Django project directory (`Backend/`) as the Python working directory. When
the server was started from the repository root, Django could not resolve
`Backend.settings`, and the WSGI application failed with:

```text
ModuleNotFoundError: No module named 'Backend.settings'
```

## Correction

[wsgi.py](wsgi.py) now adds the Django project directory to `sys.path` before
setting `DJANGO_SETTINGS_MODULE`. This makes the module resolution for
`Backend.settings` independent of the directory used to start the server.

It can now be started, for example, from the repository root with:

```bash
python Backend\manage.py runserver
```
