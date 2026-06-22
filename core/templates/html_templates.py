from typing import Dict

# ═══════════════════════════════════════════════════════════
#  📄 A 面通用模板库 
# ═══════════════════════════════════════════════════════════
JOURNAL_TEMPLATES: Dict[str, str] = {

    # ── 开源模板 1: 浅绿森系风 (Forest Breeze) ──
    "forest_breeze": """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
@page { size: 105mm 148mm; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; padding: 0; background: #fff; }
/* 💥 A6 物理安全舱 */
.a6-page {
  width: 105mm; height: 148mm;
  padding: 10mm 10mm;
  background: #F4F9F4; /* 浅葱绿打底 */
  font-family: "STKaiti", "KaiTi", "Georgia", serif;
  color: #2E4033; /* 深苔藓绿文字 */
  position: relative;
  overflow: hidden;
  border: 1px solid #DCEAD8; /* 边缘淡淡的青边 */
}
.header {
  border-bottom: 1.5px dashed #A3C6A4;
  padding-bottom: 4mm;
  margin-bottom: 5mm;
  text-align: center;
}
.meta-line { font-size: 8pt; color: #7B9C7D; letter-spacing: 1px; margin-bottom: 2mm; text-transform: uppercase;}
.title-line { font-size: 13pt; font-weight: bold; color: #3D5A40; }
.content {
  font-size: 9pt;
  line-height: 1.6;
  text-indent: 18pt;
  height: 60mm;              /* 💥 锁死高度防溢出 */
  overflow: hidden;          /* 💥 防压图结界 */
  white-space: pre-wrap;
}
.botanical-box {
  position: absolute;
  bottom: 12mm; left: 50%;
  transform: translateX(-50%);
  width: 60mm; height: 40mm;
  border: 1px solid #B5D5B6;
  background: rgba(255, 255, 255, 0.6);
  display: flex; align-items: center; justify-content: center; text-align: center;
  font-size: 8pt; color: #8A9A86;
  padding: 4mm;
  border-radius: 4px;
}
.footer-stamp {
  position: absolute; bottom: 4mm; width: 100%; text-align: center; left: 0;
  font-size: 7pt; color: #A3C6A4; font-family: sans-serif; letter-spacing: 2px;
}
</style>
</head>
<body>
<div class="a6-page">
  <div class="header">
    <div class="meta-line">✦ {{DATE}} · {{WEATHER}} ✦</div>
    <div class="title-line">{{TITLE}}</div>
  </div>
  <div class="content">{{CONTENT}}</div>
  <div class="botanical-box">{{VISUAL_ZONE}}</div>
  <div class="footer-stamp">- DUAL-STAR JOURNAL ENGINE -</div>
</div>
</body>
</html>""",

    # ── 开源模板 2: 极简米色风 (Minimal Oat) ──
    "minimal_oat": """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
@page { size: 105mm 148mm; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; padding: 0; background: #fff; }
/* 💥 A6 物理安全舱 */
.a6-page {
  width: 105mm; height: 148mm;
  padding: 12mm 10mm;
  background: #FAF8F5; /* 温润燕麦色 */
  font-family: "Helvetica Neue", "Microsoft YaHei", sans-serif;
  color: #4A4036; /* 暖棕色文字 */
  position: relative;
  overflow: hidden;
}
.meta-box {
  font-size: 7.5pt;
  color: #9A8C7C;
  margin-bottom: 6mm;
  display: flex;
  justify-content: space-between;
  border-top: 1px solid #E5DCD3;
  border-bottom: 1px solid #E5DCD3;
  padding: 2mm 0;
}
.title-line { 
  font-size: 15pt; 
  font-weight: 600; 
  color: #38302A; 
  margin-bottom: 5mm; 
}
.content {
  font-size: 9pt;
  line-height: 1.7;
  height: 65mm;              /* 💥 锁死高度防溢出 */
  overflow: hidden;          /* 💥 防压图结界 */
  white-space: pre-wrap;
  color: #5C4D43;
}
.polaroid-box {
  position: absolute;
  bottom: 10mm; left: 10mm;
  width: 45mm; height: 45mm;
  border: 1.5px dashed #D7CEC7;
  display: flex; align-items: center; justify-content: center; text-align: center;
  font-size: 8pt; color: #A69B8F;
  padding: 3mm;
}
</style>
</head>
<body>
<div class="a6-page">
  <div class="meta-box">
    <span>DATE: {{DATE}}</span>
    <span>WTH: {{WEATHER}}</span>
  </div>
  <div class="title-line">{{TITLE}}</div>
  <div class="content">{{CONTENT}}</div>
  
  <div class="polaroid-box">{{VISUAL_ZONE}}</div>
</div>
</body>
</html>"""
}
# ═══════════════════════════════════════════════════════════
#  📄 B 面专属模板库 (V14.1 - A6 完美归位定稿版)
# ═══════════════════════════════════════════════════════════
SIDE_B_TEMPLATES: Dict[str, str] = {
    # ── 风格1：极简打卡风 (Minimal Tracker) ────────────────
    "minimal_tracker": """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
@page { size: 105mm 148mm; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; padding: 0; background: #fff; }
/* 💥 保留物理容器防空白页，恢复正常的 8mm 内边距 */
.a6-page {
  width: 105mm; height: 148mm;
  padding: 10mm 8mm; 
  font-family: "STKaiti", "KaiTi", serif;
  color: #3A3A3A;
  position: relative;
  overflow: hidden;
}
.header { border-bottom: 1px solid {{GHOST_COLOR}}; padding-bottom: 2mm; margin-bottom: 4mm; display: flex; justify-content: space-between; font-size: 10pt; color: {{GHOST_COLOR}}; font-weight: bold; }
.tracker-box { border: 1px dashed rgba(0,0,0,0.15); padding: 4mm; border-radius: 4px; font-size: 9pt; margin-bottom: 5mm; }
.track-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 3mm; }
.check-box { width: 4mm; height: 4mm; border: 1px solid #A0A0A0; display: inline-block; vertical-align: middle; margin-left: 2mm; margin-right: 1mm; }
.stars { font-size: 12pt; color: #B0B0B0; letter-spacing: 2px; }
.weather-icons { font-size: 11pt; color: #888; }
</style>
</head>
<body>
<div class="a6-page">
  <div class="header">
    <span>✦ Ophelia's Log ✦</span>
    <span>DATE: _________</span>
  </div>
  <div class="tracker-box">
    <div class="track-row">
      <span>Weather: <span class="weather-icons">☀️ ☁️ 🌧️ ❄️ ( ____ )</span></span>
    </div>
    <div class="track-row">
      <span>Sleep: _____:_____</span>
      <span>Wake: _____:_____</span>
    </div>
    <div class="track-row">
      <span>Meds <div class="check-box"></div></span>
      <span>Coffee <div class="check-box"></div></span>
      <span>Feeling: <span class="stars">☆ ☆ ☆ ☆ ☆</span></span>
    </div>
  </div>
  {{GHOST_BOXES_HTML}}
</div>
</body>
</html>""",

    # ── 风格2：侧边栏排版 (Sidebar Journal) ──────────────
    "sidebar_journal": """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
@page { size: 105mm 148mm; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; padding: 0; background: #fff; }
/* 💥 保留物理容器防空白页 */
.a6-page {
  width: 105mm; height: 148mm;
  font-family: "STKaiti", "KaiTi", serif;
  color: #3A3A3A;
  position: relative;
  overflow: hidden;
}
.sidebar { 
  position: absolute; top: 0; left: 0; /* 💥 完美归位：回到左侧 */
  width: 30mm; height: 148mm; 
  background: rgba(0,0,0,0.03); padding: 8mm 4mm; 
  border-right: 1px dotted {{GHOST_COLOR}}; /* 💥 边框线回到右边 */
}
.main-area { 
  position: absolute; top: 0; left: 30mm; /* 💥 主书写区回到右侧 */
  width: 75mm; height: 148mm; 
  padding: 8mm 6mm; 
}
.track-item { font-size: 8pt; margin-bottom: 5mm; color: #666; }
.track-title { font-weight: bold; color: {{GHOST_COLOR}}; margin-bottom: 1mm; font-size: 8.5pt; }
.check-box { width: 3.5mm; height: 3.5mm; border: 1px solid #A0A0A0; display: inline-block; vertical-align: middle; }
.stars { font-size: 10pt; color: #A0A0A0; }
</style>
</head>
<body>
<div class="a6-page">
  <div class="sidebar">
    <div class="track-item">
      <div class="track-title">TIME</div>
      Zzz: _____<br>Up: _____
    </div>
    <div class="track-item">
      <div class="track-title">BODY</div>
      <div class="check-box"></div> Meds<br><br>
      <div class="check-box"></div> Coffee
    </div>
    <div class="track-item">
      <div class="track-title">MOOD</div>
      <div class="stars">☆☆☆☆☆</div>
    </div>
    <div class="track-item">
      <div class="track-title">WEATHER</div>
      ________
    </div>
  </div>
  <div class="main-area">
    <div style="font-size: 11pt; color: {{GHOST_COLOR}}; margin-bottom: 4mm; font-weight:bold;">Record.</div>
    {{GHOST_BOXES_HTML}}
  </div>
</div>
</body>
</html>"""
}