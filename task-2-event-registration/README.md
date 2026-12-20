**Live Site:** [https://scouty-steeluxe.github.io/virtual-works/task-2-event-registration/](https://scouty-steeluxe.github.io/virtual-works/task-2-event-registration/)

# Nexus '26 — Event Registration Form with Validation

An accessible college event registration form built with semantic HTML5, high-contrast CSS, and vanilla JavaScript validation.

## Features
- **Complete Field Set:** Full Name, Email, 10-digit Phone Number, Year of Study (`<select>`), Workshop Choice (radio buttons), and Terms Agreement checkbox.
- **Instant & Accessible Validation:**
  - Submitting an empty form displays all errors at once next to their respective fields.
  - Each error disappears immediately when the user corrects that field.
  - Uses `aria-describedby`, `aria-invalid`, and `aria-live` so screen readers announce errors clearly.
- **Non-Reloading Confirmation:** Valid submissions display a confirmation summary card with a generated Registration ID instead of reloading the page.
- **Keyboard & Non-Color Cues:** Full Tab/Arrow/Space/Enter navigation with visible `:focus-visible` outlines, and inline SVG icons paired with text for all error and success states.

## Files
- `index.html` — Form and confirmation summary markup
- `styles.css` — Responsive, high-contrast styling
- `script.js` — Client-side validation and DOM state handling
- `form_test_inputs.md` — Field-by-field test matrix and accessibility checks
- `README.txt` — Quick-start guide
