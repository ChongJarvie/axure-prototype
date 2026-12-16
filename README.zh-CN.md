[English](README.md) | **简体中文**

# Axure 原型绘制技能

在 Codex 中根据网页、需求或截图制作可编辑的 Axure RP 9 和 RP 11 原型。支持线稿图和高保真原型。

## 安装

复制下面这句话给 Codex。

```text
请使用 $skill-installer 从 https://github.com/ChongJarvie/axure-prototype/tree/main/skills/axure-prototype 安装 axure-prototype 技能。
```

也可以在 macOS 或 Linux 终端用 Codex 自带的技能安装器执行以下命令。

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype
```

Windows 用户也可在 PowerShell 中运行以下命令。

```powershell
py -3 "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype --method git
```

此命令要求安装 Git，使用自定义 CODEX_HOME 时请替换默认目录。安装后新开一次对话。如未识别技能，重启 Codex。手动安装时，将仓库中的 `skills/axure-prototype` 整个目录复制到 `~/.codex/skills/` 下。已安装同名技能时请先备份自己的修改。

## 使用示例

- `$axure-prototype 根据这张截图绘制可编辑原型。`
- `$axure-prototype 使用 Axure 9 画一个后台概览页线稿，包含待办、营业额和常用操作。`
- `$axure-prototype 使用 Axure 11 绘制高保真搜索表单，含订单号输入框和查询按钮。`

绘制前先检查本地版本。新建项目时，若只安装了一个受支持版本，默认使用它；两个都已安装但未指定时先询问。编辑已有项目时，优先使用已知兼容的版本。未明确保真度时先询问线稿或高保真。两项都缺失时一起问。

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
