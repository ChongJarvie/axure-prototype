<p align="center"><img src="skills/axure-prototype/assets/icon.png" width="68" alt="Axure Prototype"></p>

<h1 align="center">Axure Prototype · 用一句需求画出可编辑的原型</h1>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>
<p align="center"><a href="#快速开始">快速开始</a> · <a href="#使用示例">使用示例</a> · <a href="#功能与环境">功能与环境</a> · <a href="#常见问题">常见问题</a></p>

**Axure Prototype** 是一个能把文字需求、截图和网页转成原生 Axure 工程的 AI 技能（Skill）。把需求发给 Codex 或 WorkBuddy，拿到 `.rp` 后，你可以在 Axure 里单独修改标题、按钮、表格内容和状态标签。

**新工程默认生成 RP 9，也支持 RP 11。** 生成静态页只需要完整技能包和 Python 3.9+，电脑上没装 Axure 也能画。

## 先看成品

> $axure-prototype 画一个宽 1000 像素的订单管理页。顶部放深蓝色导航，右侧放「导出」和「新建订单」。表格放四笔示例订单，用不同颜色区分待发货、待付款和已完成。只画静态页面。

![订单管理页布局示意，包含导航、操作按钮和四笔订单](skills/axure-prototype/assets/examples/orders.svg)

[**下载 RP 9 示例**](skills/axure-prototype/assets/examples/orders.rp?raw=true) · [查看布局源文件](skills/axure-prototype/assets/examples/orders.json)

这个示例由 **50 个独立元件**组成。打开文件，试着把第一行的「待发货」改成「已发货」，再把「导出」移到另一侧。上图由同一份布局数据生成，实际字体和间距以 Axure 打开后的效果为准。

## 快速开始

### 1. 安装技能

**Codex 用户**可直接发送下面这句话。

```text
请使用 $skill-installer 从 https://github.com/ChongJarvie/axure-prototype/tree/main/skills/axure-prototype 安装 axure-prototype 技能。
```

**WorkBuddy 用户或手动安装**时，下载[项目压缩包](https://github.com/ChongJarvie/axure-prototype/archive/refs/heads/main.zip)，解压后将 `skills/axure-prototype` 整个文件夹放入客户端的技能目录，确保客户端可以运行本地 Python 脚本。Codex 的默认位置是 `~/.codex/skills/axure-prototype/`。更新前请备份自己的修改。

<details>
<summary>命令行安装与环境自检</summary>

使用 Codex 自带的安装器。在 macOS 终端运行

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype
```

在 Windows 的 PowerShell 中运行以下命令。此方式需要 Git，若自定义了 `CODEX_HOME`，请相应替换默认目录。

```powershell
py -3 "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo ChongJarvie/axure-prototype --path skills/axure-prototype --method git
```

进入包含 `SKILL.md` 的技能目录，运行 `python3 scripts/workflow.py start`。Windows 使用 `py -3 scripts/workflow.py start`。自检会核对模板并列出已安装的版本，不启动 Axure。看到 `{}` 表示未检测到编辑器，仍可生成静态页。

</details>

### 2. 画第一张原型

安装后新开对话。可以直接复制这条需求，或把页面名称和字段换成自己的。

```text
$axure-prototype 画一张供应商管理页，宽 1336 像素。
上方放名称搜索框和地区筛选，表格显示供应商、联系人、所在地区和合作状态。
填入五行虚构数据，先给我静态 .rp 文件。
```

没有参考图时，技能默认按 Arco Design 的颜色、字号和间距绘制高保真页面。只想讨论布局时，加一句「用灰色线框图」。

### 3. 收到文件，按需验收

技能先检查布局和输出文件，再给出 `.rp`。如果可以操作 Axure，会先问你是否需要核对画面或交互。你同意后才执行验收。未检测到可用的编辑器时自动跳过。

## 使用示例

| 你手上有什么 | 可以直接发给助手的需求 |
| --- | --- |
| 页面截图 | 按附件还原这个邀请成员弹窗，宽 480 像素，保留原图的配色和间距。请生成 RP 11，姓名和邮箱用原生输入框。 |
| 一段业务流程 | 画订单列表和详情两页。点订单编号进入详情，点「返回」回到列表，保留原筛选条件。 |
| 可访问的网页 | 参考我提供的链接，把列表和新增弹窗画进同一个工程。用示例数据演示保存，不提交真实订单。 |
| 已有工程 | 在「供应商管理.rp」中新增详情页，沿用原导航。另存为「供应商管理第二版.rp」，保留原件。 |
| 多个工程 | 把「订单.rp」和「设置.rp」按顺序并入「首页.rp」，保留同名页面，另存为「管理后台.rp」。 |

需要交互时，写清楚**点哪里、发生什么、哪些状态要保留**。参考网页时，技能只探索当前账号可访问的内容，不提交真实业务数据。

## 功能与环境

| 任务 | 技能包和 Python 3.9+ | 需要 Axure 和桌面操作权限 |
| --- | --- | --- |
| 生成 RP 9 | 文字、矩形、PNG 图片 | 可输入的原生表单控件 |
| 生成 RP 11 | 同上，另支持原生输入框 | 密码模式、输入校验等行为 |
| 批量绘制与合并 | 批量生成独立单页，检查版本和重复文件，准备备份和导入清单 | 将页面导入同一工程，处理页面和组件冲突 |
| 修改和交互 | 生成新增页面的静态部分 | 修改旧页、复用原生组件、配置跳转、动态面板和中继器 |
| 检查结果 | 布局预检、文件存在性和版本检查 | 查看画面、重开工程、预览和交互测试 |

生成器只用 Python 标准库，自带两个版本的模板。新建项目可明确指定 RP 11，已有工程沿用原版本。支持 Windows 和 macOS。Windows 版本检测已做模拟测试，编辑器操作尚未在 Windows 实机验证。

## 常见问题

**换电脑后要复制历史对话或组件库吗？**

不用。确保 `SKILL.md`、`scripts/`、`references/`、`assets/` 都在同一个技能目录。只有需要直接复用 Arco 原生组件时，才需要另行配置有权使用的[个人组件库](skills/axure-prototype/references/arco.md)。

**没同意验收，为什么仍然打开了 Axure？**

合并工程、制作交互和编辑旧文件本身需要使用编辑器。单纯生成静态页不会启动 Axure。绘制后的画面与交互验收由你决定。

**修改旧工程会覆盖原件吗？**

技能先备份原件，在工作稿里修改。跳过验收、验收未通过或原件被其他人修改时，保留工作稿和备份，不覆盖原件。若希望始终保留两版，直接指定「另存为」。

**可以自己运行生成器吗？**

可以。在技能目录运行下列命令，输出路径必须尚未被占用。Windows 将 `python3` 换为 `py -3`。

```sh
python3 scripts/build_rp9.py assets/examples/orders.json --validate
python3 scripts/build_rp9.py assets/examples/orders.json orders.rp
```

## 更多文档

[技能规则](skills/axure-prototype/SKILL.md) · [布局格式](skills/axure-prototype/references/native.md) · [组件样式](skills/axure-prototype/references/arco.md) · [多页工程](skills/axure-prototype/references/project.md) · [合并流程](skills/axure-prototype/references/merge.md) · [验收清单](skills/axure-prototype/references/checks.md)

在仓库根目录运行 `python3 -m unittest discover -s tests -v` 可测试生成器和文件结构。模板对应的 macOS 版本为 RP 9.0.0.3740 和 RP 11.0.0.4150。
