<p align="center"><img src="skills/axure-prototype/assets/icon.png" width="68" alt="Axure Prototype"></p>

<h1 align="center">Axure Prototype · From a prompt to an editable prototype</h1>

<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>
<p align="center"><a href="#quick-start">Quick start</a> · <a href="#example-prompts">Example prompts</a> · <a href="#features-and-requirements">Features and requirements</a> · <a href="#faq">FAQ</a></p>

**Axure Prototype** is an AI skill that turns a brief, screenshot, or website into a native Axure project. Describe a page to Codex or WorkBuddy, then open the resulting `.rp` in Axure to edit individual headings, buttons, table cells, and status labels.

**New projects default to RP 9. RP 11 is also supported.** To generate static pages, you only need the skill folder and Python 3.9+. You can run the generator without installing Axure.

## Try the sample

> $axure-prototype Draw a 1,000 px wide order management page with a dark blue navigation bar. Put Export and New order on the right. Show four sample orders in a table. Use different colors for To ship, Unpaid, and Complete. Make it a static page.

![Layout preview with navigation, action buttons, and four sample orders](skills/axure-prototype/assets/examples/orders-en.svg)

[**Download the RP 9 sample**](skills/axure-prototype/assets/examples/orders-en.rp?raw=true) · [View the layout source](skills/axure-prototype/assets/examples/orders-en.json)

The sample contains **50 individual widgets**. Open it in Axure, change the first status from “To ship” to “Shipped,” then move the Export button. The preview uses the same layout data as the project. Fonts and spacing may vary in Axure.

## Quick start

### 1. Install the skill

**In Codex**, send this message.

```text
Use $skill-installer to install axure-prototype from https://github.com/ChongJarvie/axure-prototype/tree/main/skills/axure-prototype
```

**For WorkBuddy or manual installation**, download the [repository archive](https://github.com/ChongJarvie/axure-prototype/archive/refs/heads/main.zip). Extract it and copy the entire `skills/axure-prototype` folder into your client's skills directory. Make sure the client can run local Python scripts. The default destination for Codex is `~/.codex/skills/axure-prototype/`. Back up any local changes before updating.

<details>
<summary>Command-line installation and environment check</summary>

To use the Codex installer on macOS, run this command in Terminal.

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype
```

On Windows, run this command in PowerShell with Git installed. If you set `CODEX_HOME`, replace the default directory with your own path.

```powershell
py -3 "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype --method git
```

From the directory containing `SKILL.md`, run `python3 scripts/workflow.py start` or `py -3 scripts/workflow.py start` on Windows. The check inspects the templates and lists detected editors without launching Axure. An empty result (`{}`) means no editor was found. Static generation still works.

</details>

### 2. Draw your first page

Open a new conversation after installation. Copy this prompt or substitute your own page and fields.

```text
$axure-prototype Draw a 1,336 px wide supplier directory.
Put a name search box and region filter above a table with columns for supplier,
contact, region, and partnership status. Use five fictional records.
Send me a static .rp file first.
```

Without a visual reference, the skill uses Arco Design colors, typography, and spacing for a high-fidelity layout. For an early layout review, ask for a grayscale wireframe.

### 3. Get the file and choose whether to review it

The skill checks the layout and output file, then shares the `.rp`. If desktop access and a compatible editor are available, it asks whether you want a visual or interaction review. The review runs only with your approval. It is skipped automatically when no editor is available.

## Example prompts

| Starting point | What to ask |
| --- | --- |
| Screenshot | Recreate the attached invitation dialog at 480 px wide. Match the colors and spacing. Use RP 11 with native name and email fields. |
| User flow | Create an order list and a detail page. Clicking an order ID opens its details. Back returns to the list with the filters intact. |
| Website | Use the URL I shared to recreate the list and its add-order dialog in one project. Simulate saving with sample data. Do not submit live orders. |
| Existing project | Add a detail page to Suppliers.rp using the existing navigation. Save it as Suppliers v2.rp and keep the original. |
| Multiple projects | Import Orders.rp and Settings.rp into Home.rp in that order. Keep pages with matching names and save the result as Admin.rp. |

For interactions, specify **what the user clicks, what happens next, and what state should persist**. When exploring websites, the skill stays within the current account's access and avoids submitting live data.

## Features and requirements

| Task | Skill folder and Python 3.9+ | Axure with desktop access |
| --- | --- | --- |
| Generate RP 9 | Text, rectangles, PNG images | Native text inputs |
| Generate RP 11 | All of the above plus native text inputs | Password masking, validation rules |
| Batch creation and merging | Generate separate single-page files, check versions and duplicates, prepare backups and an import queue | Import pages into one project and resolve page or component conflicts |
| Editing and interactions | Generate static layouts for new pages | Edit existing pages, reuse native components, add navigation, dynamic panels, and repeaters |
| Checks | Validate layouts and check output files and versions | Inspect visuals, reopen saved files, preview and test interactions |

The generators use only the Python standard library and include templates for both versions. Request RP 11 explicitly for a new project. Existing projects retain their version. The skill supports Windows and macOS. Windows detection has been tested with simulated installations. Desktop editing still needs verification on a Windows machine.

## FAQ

**Do I need my chat history or a component library on a new machine?**

No. Keep `SKILL.md`, `scripts/`, `references/`, and `assets/` together. To reuse native Arco components directly, configure a [local component library](skills/axure-prototype/references/arco.md) that you have permission to use.

**Why did Axure open before I approved a review?**

Merging projects, adding interactions, and editing an existing file require the editor during authoring. Generating a static page alone does not launch Axure. The final review is optional.

**Will the skill overwrite an existing project?**

It backs up the original and edits a working copy. If you skip the review, a check fails, or the original changes during editing, the skill keeps the working copy and backup without replacing the original. Ask to save under a new name to keep both versions permanently.

**Can I run the generator myself?**

Yes. Run these commands from the skill directory with an unused output path. On Windows, replace `python3` with `py -3`.

```sh
python3 scripts/build_rp9.py assets/examples/orders-en.json --validate
python3 scripts/build_rp9.py assets/examples/orders-en.json orders.rp
```

## Further reading

[Skill instructions](skills/axure-prototype/SKILL.md) · [Layout format](skills/axure-prototype/references/native.md) · [Component styles](skills/axure-prototype/references/arco.md) · [Multi-page projects](skills/axure-prototype/references/project.md) · [Merging projects](skills/axure-prototype/references/merge.md) · [Review checklist](skills/axure-prototype/references/checks.md)

Run `python3 -m unittest discover -s tests -v` from the repository root to test generation and file structure. The templates correspond to macOS builds 9.0.0.3740 and 11.0.0.4150.
