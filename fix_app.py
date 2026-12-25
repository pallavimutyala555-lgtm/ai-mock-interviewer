"""Run once with: python fix_app.py  (then delete this file)."""

import re
from pathlib import Path

app = Path("app.py")
code = app.read_text(encoding="utf-8")
Path("app_backup.py").write_text(code, encoding="utf-8")

# Each pair is (text to find, replacement).
changes = [
    ("ask 2 short questions", "ask 3 short questions"),
    ("about two minutes and ends by itself after at most 3 minutes",
     "about 90 seconds and ends by itself after at most 2 minutes"),
    ("Uses up to 3 free avatar minutes", "Uses up to 2 free avatar minutes"),
    ('if st.button("Continue", disabled=uploaded is None, key="resume_continue"):',
     'clicked = st.button("Continue", disabled=uploaded is None, key="resume_continue")\n'
     '    if clicked or (st.session_state.pop("retry_questions", False) and uploaded):'),
    ('st.button("Try again", key="try_questions")',
     'st.button("Try again", key="try_questions",\n'
     '                      on_click=lambda: st.session_state.update(retry_questions=True))'),
]
for old, new in changes:
    print("fixed" if old in code else "NOT FOUND", "-", old[:50])
    code = code.replace(old, new)

# Show only one "Use text mode" button when the transcript fails.
pattern = r' +elif st\.button\("Use text mode"\):.*?key="score_text_fallback"\):\n'
new = '            if st.button("Use text mode", key="score_text_fallback"):\n'
code, count = re.subn(pattern, lambda m: new, code, flags=re.DOTALL)
print("fixed" if count else "NOT FOUND", "- duplicate text mode button")

app.write_text(code, encoding="utf-8")
