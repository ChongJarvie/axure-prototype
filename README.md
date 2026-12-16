**English** | [简体中文](README.zh-CN.md)

# Axure Prototype for Codex

Turn websites, screenshots, and requirements into editable Axure RP 9 or RP 11 projects on Windows and macOS. Choose a wireframe to review layout and flow, or a high-fidelity prototype to match visual details.

## Install

Paste this into Codex.

```text
Use $skill-installer to install https://github.com/ChongJarvie/axure-prototype/tree/main/skills/axure-prototype
```

Alternatively, run one of the following commands with Git installed.

**Windows · PowerShell**

```powershell
py -3 "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype --method git
```

**macOS · Terminal**

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype --method git
```

If you set CODEX_HOME on Windows, replace the default .codex directory with that path. For manual installation copy [the skill folder](skills/axure-prototype) into ~/.codex/skills/. Back up local changes before updating. Restart Codex after installation.

## Try it

- `$axure-prototype Create an editable prototype from this screenshot.`
- `$axure-prototype Draw a dashboard wireframe in RP 9 with tasks and revenue cards.`
- `$axure-prototype Build a high-fidelity order search form in RP 11.`

The skill detects installed versions before drawing. For a new project it uses the only installed supported version, or asks if both are available and none was specified. Existing projects use their known compatible version. It asks about fidelity whenever the request leaves it open.

## Recreate a website or module

`$axure-prototype Recreate this website as a high-fidelity RP 11 project: https://example.com/forms. Explore the list, open the Add Form dialog, and reproduce its editable fields, cancel, validation and simulated save within one project.`

Use a browser session that can access the site and a computer with the matching Axure editor. The skill maps pages and states, then replays the resulting flows in Axure Preview. It does not submit real records as part of exploration. See the [project workflow and coverage check](skills/axure-prototype/references/project.md).

## Requirements and testing

Use Python 3.9+ and the matching Axure editor. Desktop automation needs desktop access. The generators use only the Python standard library and create new single-page files without overwriting existing projects.

| Editor | Generated widgets | Tested on macOS |
| --- | --- | --- |
| RP 9 | Rectangles, text, PNG images | 9.0.0.3740 |
| RP 11 | Rectangles, text, text fields, PNG images | 11.0.0.4150 |

Windows detection checks registry entries and common installation folders, then reads executable versions using Windows PowerShell. Detection has been tested with simulated installations. Opening and editing on Windows still need verification on a Windows computer. Custom installations may require manual path selection.

Use the editor for interactions, dynamic panels, repeaters and multi-page changes. Verify other builds in the target editor. Axure software and licenses are separate.

The builders accept `--validate` in place of an output path to check a layout without writing a project. To run the generator tests from a checkout: `python -m unittest discover -s tests -v`. These tests check the CLI and generated file structure, not the Axure editor or preview.

[Skill instructions](skills/axure-prototype/SKILL.md) · [Layout format](skills/axure-prototype/references/native.md)
