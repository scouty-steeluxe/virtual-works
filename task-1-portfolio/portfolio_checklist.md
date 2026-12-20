# Portfolio Pre-Submission Checklist

Use this checklist before submitting your GitHub repository.

## 1. Page Structure
- [x] **Header with name & navigation:** `<header>` contains the brand name and `<nav>` links (`About`, `Skills`, `Projects`, `Contact`).
- [x] **Sections included:** About (with profile image), Skills, Projects (3 cards with images), and Contact.
- [x] **Semantic landmarks:** `<header>`, `<nav>`, `<main>`, `<section>`, and `<footer>` are used properly.
- [x] **Exactly one `<h1>`:** Only the main hero heading uses `<h1>`; section titles use `<h2>` and card titles use `<h3>`.

## 2. Mobile-First & Responsive Checks
- [x] **Mobile-first CSS:** Base styles target small screens; `@media (min-width: 768px)` and `@media (min-width: 1024px)` enhance layout for tablets and laptops.
- [ ] **360px DevTools check:**
  1. Open `index.html` in Chrome/Edge.
  2. Press `F12` -> click **Toggle Device Toolbar** (`Ctrl + Shift + M`).
  3. Set width to `360px`.
  4. Scroll from top to bottom and verify **zero sideways scrolling**.

## 3. Accessibility & Contrast
- [x] **Alt text:** Every `<img>` has descriptive `alt` text and explicit `width`/`height` attributes.
- [x] **Color contrast:**
  - Primary text `#1A1917` on `#FAF8F5` background (~16.8:1, passes AAA).
  - Secondary text `#57534E` on `#FAF8F5` background (~7.1:1, passes AAA).
  - Accent `#B43B09` with `#FFFFFF` button text (~5.7:1, passes AA).
- [x] **Keyboard navigation:** Pressing `Tab` reveals a skip link and visible focus rings on all links/buttons.

## 4. W3C HTML Validator & Link Check
- [ ] Go to [https://validator.w3.org/](https://validator.w3.org/) -> **Validate by File Upload** -> upload `index.html` -> confirm **0 errors**.
- [ ] Click every navigation link, CTA button, and footer "Back to top" link to verify smooth scrolling and working destinations.

## 5. Publishing Free with GitHub Pages
1. Create a new **public** repository on GitHub (e.g., `responsive-portfolio`).
2. Push all files inside `task-1-portfolio/` to the `main` branch.
3. On GitHub, open **Settings -> Pages**.
4. Under **Build and deployment**, set **Source** to **Deploy from a branch**, select `main` and `/ (root)`, and click **Save**.
5. Wait ~1 minute for the live URL (`https://your-username.github.io/responsive-portfolio/`).
6. Paste that live URL at the very top of `README.md`.
