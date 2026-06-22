# 🖨️ 物理降落避坑指南：打印机与渲染引擎配置

Dual-Star Journal Engine 之所以能打破次元壁，核心依赖于极其稳定的物理渲染与打印管线。为了确保系统能够全自动、零干预地吐出 A6 纸张，你需要进行以下基础配置。

## ⚙️ 1. 安装核心渲染引擎：wkhtmltopdf

这是我们将 AI 生成的 HTML 模板精准锁定为 A6 尺寸 PDF 的核心引擎。
由于它涉及到系统底层的 Webkit 渲染，**不能直接通过 pip 安装**。

**Windows 用户：**
1. 前往官方 GitHub Releases 或 wkhtmltopdf 官网下载 `.exe` 安装包。
2. 正常安装（建议保持默认路径 `C:\Program Files\wkhtmltopdf`）。
3. 安装完成后，在 Dual-Star 的控制台 (WebUI) 中将引擎路径配置为 `C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe`。

**macOS / Linux 用户：**
```bash
# macOS
brew install --cask wkhtmltopdf

# Ubuntu/Debian
sudo apt-get install wkhtmltopdf
🖨️ 2. 配置物理打印机静默输出
为了让引擎在半夜 20:00 自动执行 A 面打印时不会弹出烦人的打印确认弹窗，我们需要实现绝对静默打印。

Windows 推荐方案：SumatraPDF
这是我们经过反复验证的最佳物理投递方案。

下载极轻量级的开源阅读器 SumatraPDF。

安装完成后，确保你的本地环境变量能找到它，或者直接将它放到工具目录。

引擎底层（core/renderer.py）已经预设了 SumatraPDF 的 -silent 静默调用命令。你只需要确保系统里的默认打印机已经设置为了你要打印手账的那台机器（例如 Epson L3118）。

macOS / Linux 用户：
系统底层会自动调用 UNIX 的 lpr 命令进行静默推流，通常不需要额外部署其他 PDF 阅读器，只需确保系统已正确添加默认打印机即可。

⚠️ 3. 活页纸与打孔安全区 (Punch-hole Margin)
这是双星手账最引以为傲的“防越界”特性。

A6 活页纸通常左侧有 6 个孔。

在控制台中，我们将默认的 打孔安全防波堤 设置为了 14mm。如果你使用的是 A5 纸或者打孔较深的本子，可以在 WebUI 中自由增加这个数值。

引擎的 CSS 结界会自动压缩文字的排列空间，绝对不会让你的日记印在洞上！