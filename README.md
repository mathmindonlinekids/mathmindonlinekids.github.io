# MathMind Online

- **Showcase site:** `index.html` (English) and `ru/index.html` (Russian). Both are generated:
  edit texts in `tools/build_site.py`, layout in `tools/site_template.html`, then run `python3 tools/build_site.py`.
  Styles in `assets/site.css`, state map and request form in `assets/site.js`.
- **Diagnostic requests** go to the Google Sheet behind `config.js` (`SCRIPT_URL`), sheet **Leads**, and the sheet owner gets an email.
  The script is `apps-script/Code.gs`.
- **Daily practice pages** for students: `practice.html`, `me.html`, `hw/`, `teacher.html` (use `assets/style.css`).
