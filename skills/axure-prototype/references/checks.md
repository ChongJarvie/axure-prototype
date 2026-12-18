# 编辑器验收（仅在用户同意后执行）

先遵循主指南「交付与可选验收」。没有可用编辑器或无桌面权限时跳过。用户未同意时，不执行下列重开、视觉核对、复制测试和预览。

- Check the title, active document, ruler origin and zoom after changing windows. Locate controls again for each build. RP 9 commonly places pages, outline, libraries and masters on the left and style, interactions and notes on the right.
- Check Windows display scaling and font substitution. Inspect pasted assets for negative positions. Focus the toolbar before changing font size. Verify the saved path and file size.
- Derive grid spacing from the reference. For example, a 2880 by 1432 screenshot at double density represents 1440 by 716 logical pixels. Measure each new reference independently.
- Use native login fields with hints and a password type. Preview masking with fictional credentials only.
- Align headers and details to the same column starts. Check wrapping of long names, dates and multilingual identifiers. Adjust padding and width before reducing font size. Keep floating controls clear of the last column.
- Inspect text at 100% and page boundaries at fit zoom. Select navigation, filters, fields and buttons separately in the outline. Test text editing and discard test edits.
- Verify component links in the appropriate panel and inspect repeater rows and data. Similar rectangles alone do not establish reuse.
- Preview search hits, empty results, reset, selection counts, bulk actions and tab state when requested. Simulate payments and submissions without touching live records.
- Record opening, editing, preview and interaction results separately. Widget counts verify structure only.

## 防止空白页与复制遗漏

1. 编辑前记录原页面树和需要保留的内容。增页后确认目标标签和页面树选中项一致。粘贴后立即检查目标画布，确认内容没有留在源窗口。意外空白时暂停交付，检查选区、图层顺序、隐藏状态、动态面板初始状态、坐标、原点和缩放。修正后重新检查。
2. 对需要整页复制的独立线框，将底板与可见内容组成可编辑的原生组合，保留子元件。避免仅选中白色背景或单个文字。既有工程中先保证原交互、固定定位、组件和层级不受影响。若组合会破坏这些行为，则保留原结构并核对完整选区。
3. 保存后关闭并从磁盘重开实际工作稿。逐一打开新增或修改的页面，用适合画布的缩放查看全貌，再按 100% 核对标题、主体、底部或最末记录。确认尺寸、可见内容和预期初始状态，复查原有页面是否保留。文件大小、文字检索、元件数和选框尺寸都不足以证明页面可见。
4. 发生跨工程复制、用户需要整页复用或报告复制空白时，从重开的文件中选中完整组合或全选画布元件，实际粘贴到临时空白页，取消选中后核对可见内容和尺寸。测试页不得进入交付文件。用户报告预览空白或任务涉及运行效果时，还须在目标版本本地预览中检查实际画面。无法复现时区分已验证事实和推测原因。
