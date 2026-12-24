---
name: frontend-engineering
description: >-
  Apply frontend engineering, static-mirror asset integrity, UI state/async safety,
  WCAG 2.2 accessibility, and browser verification standards when building or auditing
  UI components, static mirrors, client JS/CSS, localized bundles, or web manifests.
---

# Frontend Engineering Skill

Use this skill for frontend, UI, and static-mirror slices without loading unrelated
backend reference docs. Align async safety and security rules with
[PRODUCTION_CODE_QUALITY.md](../../../PRODUCTION_CODE_QUALITY.md).

## When to activate

- Building or modifying UI components, HTML templates, CSS layouts, or client-side JS.
- Mirroring static sites, localized routes (`/<lang>/`), or offline/local-mode bundles.
- Wiring asset manifests, i18n locale modules, icon/art sprites, or client auth/billing shims.
- Running frontend verification, DOM/layout checks, or browser-level audits.

## UI states, async & security

- **Cover all 9 UI states:** `initial`, `loading`, `empty`, `populated`, `partial/degraded`,
  `submitting/pending`, `success`, `error`, and `offline/unauthorized/disabled`. Ensure
  user-triggered actions expose clear feedback and never strand controls in a spinner.
- **Stale-response & cancellation safety:** Increment a monotonic request/account epoch on
  session, filter, or route transitions, abort owned `AbortController` requests, and check
  the epoch before updating state or DOM (including after `await response.json()`).
- **XSS, CSP & session hygiene:** Render untrusted or user-supplied strings through text
  nodes (`textContent`), never raw `innerHTML`. Preserve strict CSP/CSRF boundaries, avoid
  unnecessary persistent credential storage, and clear private DOM/state on sign-out.
- **Clean local/offline fallbacks:** Stub or disable external analytics beacons, OAuth
  redirects, and billing calls cleanly in local mode so console/network errors do not break
  navigation, rendering, or interactive flows.

## Complete asset & manifest integrity

- **Literal HTML/CSS references:** Verify every `<script>`, `<link>`, `<img>`, `srcset`,
  `url(...)`, and `@font-face` path resolves to a real workspace file with no broken relative
  or root-relative URLs.
- **JS runtime template-interpolated paths:** Inspect bundled/module JS for dynamic path
  constructors (such as `` `/assets/course-art-v1/${name}.webp` ``, locale chunk loaders,
  or `/pro-lessons/${id}.json`) and verify every enumerated runtime target exists on disk.
- **Manifest & catalog parity:** Validate `site.webmanifest`, `/.well-known/ard.json`,
  `course-catalog.json`, and localized HTML metadata against actual files and route slugs.
- **Magic-byte header validation:** Check binary/structured assets by file signature—not
  extension alone—to catch upstream HTML fallback/404 pages saved under asset names:
  - WebP: `RIFF` + `WEBP`
  - PNG: `\x89PNG\r\n\x1a\n`
  - SVG: `<svg` (or XML + `<svg`), never `<!DOCTYPE html>` error pages
  - JSON / JS: parseable JSON / valid JS without HTML error wrappers

## Layout, keyboard & accessibility (WCAG 2.2)

- **Responsive layout:** Verify desktop (e.g., `1280x800`) and mobile (`375x812`) widths
  for overflow, clipped text, overlapping sticky headers, and usable tap targets.
- **Keyboard & semantics:** Test `Tab`/`Shift+Tab` focus order, visible focus indicators,
  `Enter`/`Space` activation, `Escape` dismissal for modals/drawers, and accessible labels
  on interactive controls and icon-only buttons.
- **Contrast & theme modes:** Check both light and dark modes (when supported) against
  WCAG 2.2 contrast thresholds, and verify RTL/long-string behavior on localized pages.
- **Real browser verification:** Run Playwright or headless browser DOM/console/layout checks
  when the environment permits; a DOM double or static HTML scan alone cannot establish
  rendered layout, focus, or accessibility. If browser execution is blocked or unavailable,
  record `NOT RUN` honestly with the exact reason.

## Output / evidence standard

Report exact, non-overlapping verification metrics:

- **Static & dynamic refs:** `<checked>` vs `<missing>` across HTML, CSS, manifests, and JS
  template-interpolated runtime paths.
- **Magic-byte header checks:** `<passed>/<total>` files verified by signature (confirming `0`
  HTML fallback pages masquerading as images, JSON, or JS).
- **Browser & accessibility scope:** exact viewports, keyboard/contrast checks run, console/page
  errors observed (`PASS`, `FAIL`, `BLOCKED`, or `NOT RUN`).
