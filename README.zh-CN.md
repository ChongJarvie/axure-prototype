[English](README.md) | **简体中文**

# Axure 原型绘制技能

在 Codex 中根据需求或截图制作可编辑的 Axure RP 9 和 RP 11 原型。支持线稿图和高保真原型。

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

绘制前先检查本地版本。只安装一个版本时默认使用它，多个版本且未指定时先询问。未明确保真度时先询问线稿或高保真。两项都缺失时一起问。

## 环境与范围

需要 Python 3.9 或以上版本。生成器仅用标准库，可在本地创建新的单页 .rp 文件，不会覆盖已有文件。支持 macOS 和 Windows 版本检测。Windows 通过注册表、常见安装目录和程序文件版本识别，已做模拟测试，尚未在 Windows 实机验证。自定义安装路径可能需要手动确认。查看、编辑及实机验证需要自行安装对应版本的 Axure RP。操作编辑器还需要 Codex 能访问桌面。

| 版本 | 脚本生成的原生元件 | 已测试环境 |
| --- | --- | --- |
| RP 9 | 矩形、文字、PNG 图片 | macOS 9.0.0.3740 |
| RP 11 | 矩形、文字、输入框、PNG 图片 | macOS 11.0.0.4150 |

复杂交互、动态面板、中继器和多页编辑需在编辑器中完成。生成器使用特定版本的模板，其他构建版本需实际打开检验。请勿直接覆盖原项目。本仓库不包含 Axure 软件、授权或用户业务原型。

参见[技能说明](skills/axure-prototype/SKILL.md)及[页面描述格式](skills/axure-prototype/references/native.md)。
