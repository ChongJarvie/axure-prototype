---
name: axure-prototype
description: Create or edit native Axure RP prototypes from websites, screenshots or requirements on Windows and macOS. Use for editable .rp projects, wireframes, interactive multi-page projects, forms and high-fidelity replicas in RP 9 and 11. 根据需求、图片和网页绘制可编辑原型，支持已有工程更新和本地 Arco Design 组件。 Skip for standalone websites, image generation, screenshot analysis or advice alone.
---

# Axure Prototype

## 先判断设计来源

用户只提供需求，未提供页面截图或设计参考链接时，默认读取并执行[本地 Arco 组件指南](references/arco.md)。业务文档链接不算视觉参考。用户指定的其他规范、明确的版本和保真度、同项目已确认的选择优先。参考图或设计链接存在时以其为准。

默认组件库流程仍先检测安装版本。新建项目未指定版本时优先使用与库匹配的 RP 9，未指定保真度时沿用库原有视觉样式，无需重复询问。已有工程使用对应版本。无法确定兼容版本时再询问。已配置组件库时直接在对应编辑器复用原生组件，未配置时根据指南中的尺寸和样式绘制，此流程优先于下方通用的版本与保真度提问规则及单页生成器规则。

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
5. 已有工程的增页、重绘、修复和迭代都按下方「更新已有工程」执行。仅首次创建独立的单页静态工程时使用[布局指南](references/native.md)和对应版本的生成器，生成前用 --validate 预检。RP 9 表单输入控件、多页、组合、复用组件和交互均在对应版本编辑器中制作。
6. 交付前执行[编辑器检查](references/checks.md)。逐页检查实际画面，结构检查不能代替视觉验证。发现意外空白、内容缺失或原有功能受损时先修复并复测。
7. 用用户的语言简短说明完成了什么，提供最终 .rp 文件的绝对路径链接。仅说明影响本次需求的限制、未完成项或未验证项。用户只要求绘制时，省略静态原型免责声明和未要求的交互清单。用户明确要求的交互须实现并测试，未达成时如实说明。不要把用户数据写入共享模板。

## 更新已有工程

- 以用户指定的工程为准，核对完整路径、活动窗口、原有页面和未保存修改。沿用已确认的版本及保真度。记录原文件摘要，在同一文件系统的本次专用临时目录中备份磁盘原件，核对摘要一致。备份不打开。
- 原件已打开时，在同一窗口「另存为」唯一工作稿。若含未保存修改，编辑前再备份该工作稿以保留最新状态。原件未打开时，直接复制原件为工作稿并只打开工作稿。后续增页、修改、返工都在该工作稿内完成。不要反复新建工程、按轮次另存或用单页生成器重建现有文件。
- 先在编辑器内检查，再保存工作稿并关闭重开，按检查清单复核。只关闭本次操作的窗口，不能丢弃用户修改。若原件有并发修改或仍在其他可写窗口中打开，先解决冲突，避免旧窗口回写。校验失败或无法完成时保留原件、工作稿和备份，不覆盖原件。
- 校验通过后，除非用户指定另存或升级需保留原版，确认原路径内容仍与开始时一致，关闭已保存的工作稿，再用同一文件系统的原子替换将工作稿放回原路径。重新打开最终路径，确认页面与工作稿一致并定位到目标页。失败时保留备份，确认无其他修改后恢复原件。
- 最终复核通过才清理本次创建的临时备份和测试文件。按记录的精确路径清理，保留用户已有备份、其他版本及未确认归属的文件。只交付用户要求的文件。
