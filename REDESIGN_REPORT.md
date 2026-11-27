# BBU Campus UI Redesign Notes

## Design direction
- New identity: BBU Campus — Academic Management.
- Midnight navy sidebar, teal primary actions, warm-white workspace, muted blue-grey surfaces.
- Responsive sidebar navigation, compact account menu, redesigned dashboard, live statistic cards, quick-access links, role-permission overview, and refreshed sign-in page.
- Existing Khmer role descriptions remain available.

## Preserved application architecture
- Django 4.2 and Django REST Framework remain the application stack.
- Student, Course, and Enrollment models and their relationships are unchanged.
- Existing app URLs, view functions, forms, migrations, REST API, authentication, authorization, and database configuration are retained.
- Dashboard totals continue to be queried from the database.

## Changed files
- `templates/base.html` — new shared application shell and responsive sidebar/topbar.
- `templates/home.html` — redesigned dashboard using existing context data.
- `templates/registration/login.html` — redesigned login page; no demo passwords displayed.
- `static/css/style.css` — new visual system and shared component styling.
- `static/js/main.js` — responsive sidebar interactions and message dismissal.
- `student_system/views.py` — retained live counts and role descriptions while removing password values from dashboard context.
- `student_system/settings.py` — removed the committed hardcoded SECRET_KEY fallback; development generates a temporary key if none is configured, production requires an environment key.
- `students/tests.py` — homepage test now verifies role overview and absence of password disclosure.
- `students/management/commands/setup_test_data.py`, `scripts/generate_khmer_data.py`, `app.py`, `build.sh`, `setup.sh` — removed predictable demo-password output/defaults; generated credentials are random when not explicitly supplied, existing passwords are preserved, and local admin creation uses Django’s interactive command.
- `README.md` — updated environment and credential setup guidance.
- `lessons/INSTRUCTIONS_KH.md`, `development_plan/PRODUCTION_CONFIG_COMPLETE.md` — removed an old hardcoded development secret from documentation.

## Database and migrations
No model fields, relationships, or migrations were changed.

## Verification status
- Python source compilation: passed (`python -m compileall`).
- HTML tokenization and Django template delimiter balance: passed.
- JavaScript syntax check: passed when Node.js is available.
- Public templates and README checked for the three demo password strings: none found.
- Test/deployment seed routines no longer print or reset accounts to predictable demo passwords.
- Django system checks and automated test suite could not be run in this environment because Django dependencies are not installed and package installation was blocked by unavailable network access. Run the project's test suite locally after installing `requirements.txt`.
