/**
 * Nexus '26 Event Registration — Accessible Client-Side Validation
 * - Validates all required fields, email format, and 10-digit phone number.
 * - Shows every error at once when submitting an empty/incomplete form.
 * - Clears each field's error immediately as soon as it is corrected.
 * - Displays errors and success with text + SVG icons (never color alone).
 * - Announces errors via aria-describedby, aria-invalid, and aria-live.
 */

(function () {
  "use strict";

  const form = document.getElementById("registration-form");
  const formSection = document.getElementById("form-section");
  const confirmationSection = document.getElementById("confirmation-section");
  const confirmationHeading = document.getElementById("confirmation-heading");
  const errorSummary = document.getElementById("error-summary");
  const errorSummaryCount = document.getElementById("error-summary-count");
  const resetBtn = document.getElementById("reset-btn");
  const registerAnotherBtn = document.getElementById("register-another-btn");

  const fullNameInput = document.getElementById("fullName");
  const emailInput = document.getElementById("email");
  const phoneInput = document.getElementById("phone");
  const yearSelect = document.getElementById("yearOfStudy");
  const workshopRadios = Array.from(document.querySelectorAll('input[name="workshop"]'));
  const termsCheckbox = document.getElementById("terms");

  const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const PHONE_REGEX = /^\d{10}$/;

  const ERROR_ICON_SVG =
    '<svg class="status-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">' +
    '<path fill="currentColor" d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"/>' +
    "</svg>";

  function setFieldError(fieldName, message) {
    const group = document.querySelector(`[data-field="${fieldName}"]`);
    const errorEl = document.getElementById(`${fieldName}-error`);
    if (!group || !errorEl) return;

    const control =
      fieldName === "workshop" ? workshopRadios[0] : document.getElementById(fieldName);

    if (message) {
      group.classList.add("is-invalid");
      errorEl.innerHTML = `${ERROR_ICON_SVG}<span>Error: ${message}</span>`;
      if (fieldName === "workshop") {
        workshopRadios.forEach((r) => r.setAttribute("aria-invalid", "true"));
      } else if (control) {
        control.setAttribute("aria-invalid", "true");
      }
    } else {
      group.classList.remove("is-invalid");
      errorEl.innerHTML = "";
      if (fieldName === "workshop") {
        workshopRadios.forEach((r) => r.removeAttribute("aria-invalid"));
      } else if (control) {
        control.removeAttribute("aria-invalid");
      }
    }
  }

  function validateFullName() {
    const value = fullNameInput.value.trim();
    if (!value) {
      return "Please enter your full name.";
    }
    if (value.length < 2) {
      return "Full name must be at least 2 characters.";
    }
    return "";
  }

  function validateEmail() {
    const value = emailInput.value.trim();
    if (!value) {
      return "Please enter your email address.";
    }
    if (!EMAIL_REGEX.test(value)) {
      return "Enter a valid email address (e.g., name@domain.com).";
    }
    return "";
  }

  function validatePhone() {
    const raw = phoneInput.value.trim();
    if (!raw) {
      return "Please enter your 10-digit phone number.";
    }
    // Strip spaces or hyphens only to check if user typed formatting, or require exact 10 digits
    const digitsOnly = raw.replace(/[\s\-()]/g, "");
    if (!PHONE_REGEX.test(digitsOnly)) {
      return "Phone number must contain exactly 10 digits (e.g., 9876543210).";
    }
    return "";
  }

  function validateYear() {
    if (!yearSelect.value) {
      return "Please select your year of study.";
    }
    return "";
  }

  function validateWorkshop() {
    const selected = workshopRadios.some((radio) => radio.checked);
    if (!selected) {
      return "Please choose one workshop track.";
    }
    return "";
  }

  function validateTerms() {
    if (!termsCheckbox.checked) {
      return "You must agree to the Event Code of Conduct to register.";
    }
    return "";
  }

  const validators = {
    fullName: validateFullName,
    email: validateEmail,
    phone: validatePhone,
    yearOfStudy: validateYear,
    workshop: validateWorkshop,
    terms: validateTerms,
  };

  function validateSingleField(fieldName) {
    const message = validators[fieldName]();
    setFieldError(fieldName, message);
    return !message;
  }

  function updateSummaryBannerIfVisible() {
    if (errorSummary.hidden) return;
    const remainingErrors = Object.keys(validators).filter((key) => validators[key]() !== "");
    if (remainingErrors.length === 0) {
      errorSummary.hidden = true;
      errorSummaryCount.textContent = "";
    } else {
      errorSummaryCount.textContent = ` (${remainingErrors.length} remaining)`;
    }
  }

  // Clear or update each error as soon as the user corrects the field
  fullNameInput.addEventListener("input", () => {
    if (fullNameInput.getAttribute("aria-invalid") === "true" || validateFullName() === "") {
      validateSingleField("fullName");
      updateSummaryBannerIfVisible();
    }
  });

  emailInput.addEventListener("input", () => {
    if (emailInput.getAttribute("aria-invalid") === "true" || validateEmail() === "") {
      validateSingleField("email");
      updateSummaryBannerIfVisible();
    }
  });

  phoneInput.addEventListener("input", () => {
    if (phoneInput.getAttribute("aria-invalid") === "true" || validatePhone() === "") {
      validateSingleField("phone");
      updateSummaryBannerIfVisible();
    }
  });

  yearSelect.addEventListener("change", () => {
    validateSingleField("yearOfStudy");
    updateSummaryBannerIfVisible();
  });

  workshopRadios.forEach((radio) => {
    radio.addEventListener("change", () => {
      validateSingleField("workshop");
      updateSummaryBannerIfVisible();
    });
  });

  termsCheckbox.addEventListener("change", () => {
    validateSingleField("terms");
    updateSummaryBannerIfVisible();
  });

  // Form Submission
  form.addEventListener("submit", (event) => {
    event.preventDefault();

    const fieldOrder = ["fullName", "email", "phone", "yearOfStudy", "workshop", "terms"];
    let firstInvalidElement = null;
    let errorCount = 0;

    fieldOrder.forEach((fieldName) => {
      const message = validators[fieldName]();
      setFieldError(fieldName, message);

      if (message) {
        errorCount += 1;
        if (!firstInvalidElement) {
          firstInvalidElement =
            fieldName === "workshop" ? workshopRadios[0] : document.getElementById(fieldName);
        }
      }
    });

    if (errorCount > 0) {
      errorSummary.hidden = false;
      errorSummaryCount.textContent = ` (${errorCount} ${errorCount === 1 ? "issue" : "issues"} found)`;
      if (firstInvalidElement) {
        firstInvalidElement.focus();
      }
      return;
    }

    // Valid! Show Confirmation Summary without reloading the page
    errorSummary.hidden = true;

    const selectedWorkshop = workshopRadios.find((r) => r.checked).value;
    const cleanPhone = phoneInput.value.trim().replace(/[\s\-()]/g, "");
    const regId = "NX26-" + Math.floor(100000 + Math.random() * 900000);

    document.getElementById("summary-id").textContent = regId;
    document.getElementById("summary-name").textContent = fullNameInput.value.trim();
    document.getElementById("summary-email").textContent = emailInput.value.trim();
    document.getElementById("summary-phone").textContent = cleanPhone;
    document.getElementById("summary-year").textContent = yearSelect.value;
    document.getElementById("summary-workshop").textContent = selectedWorkshop;

    formSection.hidden = true;
    confirmationSection.hidden = false;
    confirmationHeading.focus();
  });

  // Reset Button clears errors too
  resetBtn.addEventListener("click", () => {
    Object.keys(validators).forEach((fieldName) => setFieldError(fieldName, ""));
    errorSummary.hidden = true;
    errorSummaryCount.textContent = "";
  });

  // Register Another Attendee
  registerAnotherBtn.addEventListener("click", () => {
    form.reset();
    Object.keys(validators).forEach((fieldName) => setFieldError(fieldName, ""));
    errorSummary.hidden = true;
    errorSummaryCount.textContent = "";
    confirmationSection.hidden = true;
    formSection.hidden = false;
    fullNameInput.focus();
  });
})();
