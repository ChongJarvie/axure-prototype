---
name: axure-prototype
description: Create or edit native Axure RP prototypes from screenshots, requirements or text on Windows and macOS. Use for editable .rp projects, wireframes, forms and high-fidelity replicas in RP 9 and 11. Check installed versions and confirm fidelity before drawing. Skip for standalone websites, image generation, screenshot analysis or advice alone.
---

# Axure Prototype

## Before drawing

For each new drawing, redraw or edit, run [the detector](scripts/detect_axure.py) read-only from the skill directory. Use `py -3 scripts/detect_axure.py` on Windows or `python3 scripts/detect_axure.py` on macOS. On Windows, use `python` if the launcher is unavailable and Python 3.9+ is installed. The JSON maps major versions to installed paths and builds. Windows checks both registry views and common program folders, then uses Windows PowerShell to read executable metadata. macOS checks application bundles and Spotlight.

Verify custom paths or conflicting results manually using file properties or bundle metadata. Ignore installers, caches, file associations and past sessions. Count multiple copies of the same major version once.

- Honor an explicit available version. Otherwise use the only installed version automatically. If several are installed, list them and ask which to use, even for an existing project.
- If no version is found, the requested version is unavailable or the project is incompatible, explain the issue and ask how to proceed. Never silently install, upgrade or switch versions.
- If fidelity is missing, ask in the user's language, “Would you like a wireframe for layout and flow or a high-fidelity prototype matching colors, typography and details?” Offer both choices. Ask both missing questions together. Wait for a clear answer before launching Axure, opening projects, generating files or sketching. Never infer a choice from silence.
- Low fidelity or grayscale structure means wireframe. Pixel-perfect visual reproduction means high fidelity. A colorful screenshot, attachment text, native widgets or requested interactions alone do not determine fidelity. Produce separate versions if both are requested.
- Preserve explicit choices during revisions of the same project unless changed. For a new project ask again unless the user explicitly refers to a known choice. Skip these questions for maintenance, inspection and advice.

## Build and verify

1. Confirm the executable path and build. On Windows use the selected executable directly, for example `& $exe $project` in PowerShell with verified absolute paths. On macOS use `open -a "$app" "$project"`. Work on copies when upgrading. For dual-version delivery author and reopen in RP 9 first, then test a copy in RP 11. Never convert by renaming or editing a version number.
2. Identify pages, states, interactions and logical dimensions. Establish navigation, margins and alignment before placing widgets. Check display scaling and canvas zoom. Avoid assuming a fixed screenshot scale.
3. Use grayscale outlines and placeholders for wireframes. For high fidelity match fonts, weights, spacing, colors, assets and control states. Treat interaction scope separately.
4. Deliver editable native .rp files. Keep text, controls, buttons, badges and records independently editable. Reserve images for actual artwork. Never flatten a page or section into a screenshot or substitute a website.
5. For new static pages follow [the layout guide](references/native.md). Use build_rp9.py for RP 9 and build_rp.py for RP 11. RP 9 fields require the editor. Use the matching editor for other versions, existing projects, multiple pages, reusable components, groups and interactions. Preserve existing behavior. Verify actual component instances and repeater data.
6. Follow [the review checklist](references/checks.md). Open the delivered file in the target editor whenever possible. Distinguish structural checks from editor and preview tests. Report unverified features explicitly.
7. Reply in the user's language with a link to the absolute .rp path, fidelity, tested behavior and static limitations. Keep user data out of shared templates.
