---
name: axure-prototype
description: Create or edit native Axure RP prototypes from websites, screenshots or requirements on Windows and macOS. Use for editable .rp projects, wireframes, interactive multi-page projects, forms and high-fidelity replicas in RP 9 and 11. Confirm the target version and fidelity before drawing. Skip for standalone websites, image generation, screenshot analysis or advice alone.
---

# Axure Prototype

## Before drawing

For each new drawing, redraw or edit, run [the detector](scripts/detect_axure.py) read-only from the skill directory. Use `py -3 scripts/detect_axure.py` on Windows or `python3 scripts/detect_axure.py` on macOS. On Windows, use `python` if the launcher is unavailable and Python 3.9+ is installed. The JSON maps major versions to installed paths and builds. Windows checks both registry views and common program folders, then uses Windows PowerShell to read executable metadata. macOS checks application bundles and Spotlight.

Verify custom paths or conflicting results manually using file properties or bundle metadata. Ignore installers, caches, file associations and past sessions. Count multiple copies of the same major version once.

- Honor an explicit available version. For a new project, use the only installed supported version (9 or 11) automatically; ask if both are available and no version was chosen. For an existing project, prefer its known compatible version; ask if compatibility is unclear. Do not infer compatibility from the filename.
- If the target editor is unavailable or desktop access is missing, explain what cannot be verified. Offer a structurally checked but unverified single-page draft only when the request fits the generator. Get agreement and an explicit target version before generating in that mode. Do not install, upgrade, switch versions, or replace the file with HTML without the user's direction.
- Ask in the user's language about fidelity only when it is unclear: wireframe for layout and flow, or high fidelity for a close visual match. Combine the version and fidelity questions if both are missing. Identify requirements while waiting, but do not draw, open the editor, or write project files before resolving the choices.
- A screenshot alone does not choose fidelity or interactions. Treat “wireframe,” “线框图,” and “线稿” as low fidelity, and an explicit request for close visual reproduction as high fidelity. Preserve explicit choices in revisions to the same project. Produce separate versions if both are requested.

## Whole-site and multi-page projects

When asked to recreate a site, module, or connected flow, follow [the website-to-project workflow](references/project.md). Open the supplied site in a permitted browser and actively inspect reachable pages and non-mutating UI states. A list and its add/edit dialog may share one URL and still require separate capture and preview. Map the observed flows, then build them in **one** editable Axure project with the matching desktop editor. Do not write to the source site while exploring. Report access or verification gaps rather than claiming complete coverage.

## Build and verify

1. Confirm the executable path and build. On Windows use the selected executable directly, for example `& $exe $project` in PowerShell with verified absolute paths. On macOS use `open -a "$app" "$project"`. Work on copies when upgrading. For dual-version delivery author and reopen in RP 9 first, then test a copy in RP 11. Never convert by renaming or editing a version number.
2. Identify pages, states, interactions and logical dimensions. Establish navigation, margins and alignment before placing widgets. Check display scaling and canvas zoom. Avoid assuming a fixed screenshot scale.
3. Use grayscale outlines and placeholders for wireframes. For high fidelity match fonts, weights, spacing, colors, assets and control states. Treat interaction scope separately.
4. Deliver editable native .rp files. Keep text, controls, buttons, badges and records independently editable. Reserve images for actual artwork. Never flatten a page or section into a screenshot or substitute a website.
5. For new static pages follow [the layout guide](references/native.md). Validate the layout with the matching generator before writing a fresh draft. RP 9 fields require the editor. Use the matching editor for other versions, existing projects, multiple pages, reusable components, groups and interactions. Preserve existing behavior. Verify actual component instances and repeater data.
6. Follow [the review checklist](references/checks.md). Open the delivered file in the target editor whenever possible. Distinguish structural checks from editor and preview tests. Report unverified features explicitly.
7. Deliver the actual .rp file via an attachment or a link the user can open. State the target version, fidelity, verified behavior and limitations in the user's language. Keep user data out of shared templates.
