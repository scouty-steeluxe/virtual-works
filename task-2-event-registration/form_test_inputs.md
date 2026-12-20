# Form Test Inputs & Accessibility Checks

Type every input below into `index.html` and verify the expected result.

## 1. Empty Form Submission Test
- **Action:** Leave all fields blank and click **Complete Registration**.
- **Expected Result:**
  - All 6 field errors appear **at once** next to their fields with a warning icon and `Error:` text.
  - The top error summary banner appears (`6 issues found`).
  - Focus moves to the first invalid field (`Full Name`).

---

## 2. Field-by-Field Test Inputs

| Field | Test Input | Expected Result |
| :--- | :--- | :--- |
| **Full Name** | *(empty)* | Error: `Please enter your full name.` |
| **Full Name** | `A` | Error: `Full name must be at least 2 characters.` |
| **Full Name** | `Ananya Sharma` | Error disappears immediately; field is valid. |
| **Email** | *(empty)* | Error: `Please enter your email address.` |
| **Email** | `ananya@` or `ananya.com` | Error: `Enter a valid email address (e.g., name@domain.com).` |
| **Email** | `ananya@college.edu` | Error disappears immediately; field is valid. |
| **Phone** | *(empty)* | Error: `Please enter your 10-digit phone number.` |
| **Phone** | `12345` or `98765abcde` | Error: `Phone number must contain exactly 10 digits (e.g., 9876543210).` |
| **Phone** | `9876543210` | Error disappears immediately; field is valid. |
| **Year of Study** | `-- Select your current year --` | Error: `Please select your year of study.` |
| **Year of Study** | `3rd Year` | Error disappears immediately; field is valid. |
| **Workshop Choice** | *(none selected)* | Error: `Please choose one workshop track.` |
| **Workshop Choice** | Select `Modern Web & Accessibility` | Error disappears immediately; card highlights. |
| **Terms Checkbox** | *(unchecked)* | Error: `You must agree to the Event Code of Conduct to register.` |
| **Terms Checkbox** | *(checked)* | Error disappears immediately; field is valid. |

---

## 3. Keyboard-Only Navigation Check
1. Click the page background, then press `Tab` repeatedly.
2. Verify:
   - First `Tab` focuses the **Skip to registration form** link.
   - Next `Tab`s move in logical order: Full Name -> Email -> Phone -> Year of Study -> Workshop Radio Group -> Terms Checkbox -> Complete Registration -> Clear Form.
   - Inside Workshop Choice, `ArrowUp` / `ArrowDown` switches between the 4 radio options.
   - `Space` toggles the Terms checkbox.
   - Every focused control shows a clear blue `3px` focus outline.

---

## 4. Screen Reader & Visual Cue Check
- [x] Every input has a `<label for="...">` and `aria-describedby` pointing to its `*-error` element.
- [x] Invalid inputs receive `aria-invalid="true"` and error containers use `aria-live="polite"`.
- [x] Errors and success states use **inline SVG icons + text** (`Error:` / `Confirmed`), not color alone.

---

## 5. Valid Submission & Confirmation Check
- **Action:** Fill all fields with valid data and press `Enter` or click **Complete Registration**.
- **Expected Result:**
  - The page does **not** reload.
  - The form hides and the **You're registered for Nexus '26!** confirmation summary appears with a generated `NX26-XXXXXX` ID and all 5 entered values.
  - Clicking **Register Another Attendee** resets the form and returns focus to Full Name.
