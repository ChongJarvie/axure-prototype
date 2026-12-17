<img src="skills/axure-prototype/assets/icon.png" width="64" alt="Axure 原型绘制">

# Axure 原型绘制｜根据需求、图片绘制

[English](README.en.md) · Axure RP 9 / 11 · Windows / macOS

在 Codex 里输入 `$axure-prototype`，再说一句你想画什么。完成后，你会拿到一个能在 Axure 里继续修改的 `.rp` 文件。

## 安装

复制下面这句话给 Codex。

```text
请使用 $skill-installer 从 https://github.com/ChongJarvie/axure-prototype/tree/main/skills/axure-prototype 安装 axure-prototype 技能。
```

<details>
<summary>手动安装和命令行安装</summary>

也可以在 macOS 终端用 Codex 自带的技能安装器执行以下命令。

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype
```

Windows 用户也可在 PowerShell 中运行以下命令。

```powershell
py -3 "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype --method git
```

此命令要求安装 Git，使用自定义 CODEX_HOME 时请替换默认目录。安装后新开一次对话。如未识别技能，重启 Codex。手动安装时，将仓库中的 `skills/axure-prototype` 整个目录复制到 `~/.codex/skills/` 下。已安装同名技能时请先备份自己的修改。

</details>

## 参考网页绘制多页原型

> $axure-prototype 参考我提供的网页链接，把订单列表、详情和新增弹窗画进同一个 RP 9 工程，做成高保真原型。用示例数据演示保存，不要修改线上订单。

## 试试这样说

**只有想法，没准备参考图**

> $axure-prototype 帮我画一个供应商管理页，宽 1336 像素。能按名称搜索、按地区筛选。每行显示供应商、联系人和合作状态。

没有截图或设计链接时，默认按 Arco Design 的样式绘制。配置好个人组件库后，还能直接复用其中的按钮和输入框。你不用逐个指定颜色和字号。

**有截图，想照着画**

> $axure-prototype 按这张截图画一个宽 900 像素的弹窗。用灰色线框就行，我想先看看布局。

附上截图或设计链接即可。如果希望连颜色、字体和间距也尽量一致，把最后一句换成「尽量和原图一样」。

**有旧文件，想加一页**

> $axure-prototype 在附件的「供应商管理.rp」里加一个「供应商详情」页。点击列表中的供应商名称就能进入详情，点「返回」回到列表。

想让按钮能点，直接说清楚**点哪里、点完发生什么**。如果只想看页面长什么样，描述布局就够了。

## 修改旧文件时，原来的内容怎么办？

![先备份原件，在副本里修改，重新打开检查，确认无误后更新原文件](skills/axure-prototype/assets/update-flow.svg)

默认保留原文件名和位置。更新后会再打开检查一次，确认无误才清理临时备份。如果检查没通过，或者期间有人改了原文件，会先保留备份，避免覆盖新的改动。

**想同时保留新旧两版？** 在需求里加一句「另存为供应商管理第二版，保留原文件」。

## 两个实用小提示

- **准备复制到其他工程？** 加一句「这页要能整页复制」。技能会把页面复制到空白页，检查文字、按钮和列表是否一起显示。
- **第一次看到 Axure 自动打开？** 复用组件、修改旧文件和检查画面时，Codex 会打开 Axure 操作。你不需要自己拖动元件。

<details>
<summary>换电脑时需要准备什么？</summary>

在新电脑上安装 Axure RP 9 或 11 和 Python 3.9 或更高版本，然后按需复制下面两项。`~` 代表你的用户主目录。

| 需要复制的内容 | 放到哪里 |
| --- | --- |
| 完整的技能文件夹 | `~/.codex/skills/axure-prototype/` |
| Arco Design 组件库文件 | `~/.codex/axure-libraries/arco/ArcoDesign_Axure_Component.rp` |

组件库可选，安装包仅包含组件索引和样式参数。只提供文字需求时，新工程优先使用与组件库匹配的 Axure RP 9。

</details>

[查看组件清单](skills/axure-prototype/references/arco.md) · [查看交付前的检查项](skills/axure-prototype/references/checks.md) · [查看技能规则](skills/axure-prototype/SKILL.md)

<details>
<summary>网站绘制范围和测试环境</summary>

## 按网站绘制整个项目

`$axure-prototype 把 https://example.com/forms 的表单管理复刻为一个 RP 11 高保真项目。打开列表和新增表单弹窗，绘制可编辑字段，并做取消、校验和模拟保存后的列表回显。`

需要能访问目标站点的浏览器，以及可操作对应版本 Axure 的电脑。技能会主动点击不会改变真实数据的入口，记录页面、弹窗与交互，再在同一个 `.rp` 内绘制和回放。不会为了探索而提交线上业务数据。详见[整站绘制流程和覆盖校验](skills/axure-prototype/references/project.md)。

## 环境与范围

需要 Python 3.9 或以上版本。生成器仅用标准库，可在本地创建新的单页 .rp 文件，不会覆盖已有文件。支持 macOS 和 Windows 版本检测。Windows 通过注册表、常见安装目录和程序文件版本识别，已做模拟测试，尚未在 Windows 实机验证。自定义安装路径可能需要手动确认。查看、编辑及实机验证需要自行安装对应版本的 Axure RP。操作编辑器还需要 Codex 能访问桌面。

| 版本 | 脚本生成的原生元件 | 已测试环境 |
| --- | --- | --- |
| RP 9 | 矩形、文字、PNG 图片 | macOS 9.0.0.3740 |
| RP 11 | 矩形、文字、输入框、PNG 图片 | macOS 11.0.0.4150 |

复杂交互、动态面板、中继器和多页编辑需在编辑器中完成。生成器使用特定版本的模板，其他构建版本需实际打开检验。请勿直接覆盖原项目。本仓库不包含 Axure 软件、授权或用户业务原型。

可以用 `--validate` 替代输出路径，预检布局但不生成原型。仓库根目录可用 `python -m unittest discover -s tests -v` 运行生成器测试。这些测试覆盖命令行和文件结构，不替代 Axure 编辑器实测。

参见[技能说明](skills/axure-prototype/SKILL.md)及[页面描述格式](skills/axure-prototype/references/native.md)。

</details>
