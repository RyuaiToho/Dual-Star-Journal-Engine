# 🎨 赛博素材库“炼丹”指南 (Sticker Vault Guide)

欢迎来到 Dual-Star Journal Engine 的“视觉炼丹炉”。

手账的灵魂在于那些充满温度的实体贴纸、胶带和印章。但 AI 是如何“看见”并“理解”这些物理素材，并在 B 面排版时给出精准搭配建议的呢？
答案是：**我们需要通过视觉大模型 (VLM) 对实体素材进行高维度的“赛博打标”，将其转化为引擎可读的 JSON 金库。**

不用担心，你不需要懂任何代码。只需要准备好你的贴纸和市面上最美好的 AI（如 GPT-4o、Claude、 Gemini 或 Deepseek），按照以下四个步骤，就能建立属于你自己的赛博素材库！

---

## 🛠️ 第一步：物理采集 (Physical Scanning)
1. 将你最喜欢的实体手账贴纸、胶带册平铺。
2. 在光线充足（最好是自然光）的环境下，用手机或扫描仪拍下高清照片。
3. 建议按“风格”或“页”来拍摄，比如一张照片里全是“复古英伦风”，另一张全是“盐系极简风”。

## 🧙‍♂️ 第二步：赛博炼丹 (Cyber-Alchemy)
打开你最喜欢的视觉大模型（强烈推荐能够精准提取 HEX 色值的模型，如 GPT-4o）。
把刚才拍好的照片发送给 AI，并**一字不差地**附上我们在第三步为你准备的「核心咒语 (Master Prompt)」。

## 📜 第三步：核心咒语 (The Master Prompt)
请复制以下咒语给你的 AI：

> **【系统指令：手账美学总监与数据打标师】**
> 我将上传一张或多张手账贴纸/胶带的照片。请你以极高的审美造诣，仔细观察这些素材，并将它们转化为严谨的 JSON 结构。
> 
> **你需要提取以下高维信息：**
> 1. `style`: 概括这页贴纸的整体美学风格（如：法式复古、千禧波普、森系田园、盐系极简）。
> 2. `dominant_colors`: 提取画面中最核心的 3-4 种主色调，为其赋予充满诗意的名称，并精准提取 HEX 色值（如：`{"name": "少女心爱心粉", "hex": "#FF758F"}`）。
> 3. `elements`: 拆解出照片中具体的贴纸元素，为其命名，并进行详细的元数据标注。
> 
> **Elements 内部结构要求：**
> - `name`: 贴纸/胶带的具体名称描述（如：Thursday飞天小茶猫、水彩风爱心重叠胶带）。
> - `layer`: 必须且只能从以下三个词中选择：
>   - `background`: 用于打底的胶带、大面积底纹。
>   - `accent`: 作为视觉中心的具体插画、大贴纸。
>   - `meta`: 功能性元素，如日期标签、星期戳、便签框、微小点缀文字。
> - `hex_color`: 该元素的代表性 HEX 色值。
> - `context_tags`: 赋予 3 个左右的情绪与场景标签（如：["周末派对", "深夜阅读", "治愈系"]）。
> - `matches_with`: 推荐与这张照片里的哪些其他贴纸搭配使用。
> 
> **请严格按照以下 JSON 格式输出，不要包含任何多余的 Markdown 解释文字：**
> ```json
> {
>   "P01": {
>     "style": "...",
>     "dominant_colors": [
>       {"name": "...", "hex": "..."}
>     ],
>     "elements": [
>       {
>         "name": "...",
>         "layer": "accent",
>         "hex_color": "...",
>         "context_tags": ["..."],
>         "matches_with": ["..."]
>       }
>     ]
>   }
> }
> ```

## 💾 第四步：封印入库 (Seal into the Vault)
1. AI 会为你生成一段极其严谨且充满美感的 JSON 代码。
2. 在 Dual-Star Journal Engine 的项目根目录下，找到 `sticker_vault.json` 文件（如果没有就新建一个）。
3. 把 AI 生成的代码粘贴进去。
4. 如果有多页贴纸，只要把顶层的 `P01` 依次改为 `P02`, `P03`，然后追加到 JSON 文件中即可。

**🎉 恭喜！你的赛博素材库已经建立完毕！**
今晚当你手动翻面触发 B 面打印时，引擎主脑就会去这个金库里翻箱倒柜，为你推送最完美的色彩与图层排版建议了！

---

# 🎨 The Cyber-Alchemy Guide: Building Your Sticker Vault

Welcome to the visual alchemy forge of the Dual-Star Journal Engine.

The soul of journaling lies in the warmth of physical stickers, tapes, and stamps. But how does an AI "see" and "understand" these physical materials to provide precise layout recommendations for your Side B?
The answer: **We use Vision-Language Models (VLMs) to perform high-dimensional "cyber-tagging" on physical assets, converting them into a JSON vault readable by the engine.**

Don't worry, you don't need to know how to code. Just prepare your stickers and the smartest AI available (like GPT-4o, Claude , or Gemini), follow these four steps, and you'll have your very own Cyber Sticker Vault!

---

## 🛠️ Step 1: Physical Scanning
1. Lay out your favorite physical journal stickers or tape books flat.
2. In a well-lit environment (natural light is best), take high-definition photos using your phone or a scanner.
3. We recommend organizing your photos by "style" or "page." For example, one photo containing only "Vintage British" elements, and another with "Minimalist" elements.

## 🧙‍♂️ Step 2: Cyber-Alchemy
Open your favorite Vision-Language Model (we highly recommend models that can accurately extract HEX color codes, such as GPT-4o).
Send the photos you just took to the AI, and include the "Master Prompt" provided in Step 3 **exactly as written**.

## 📜 Step 3: The Master Prompt
Please copy and paste the following spell to your AI:

> **[System Directive: Aesthetic Director & Data Annotator]**
> I will upload one or more photos of journal stickers/washi tapes. Please observe these materials with a high degree of aesthetic sensibility and convert them into a rigorous JSON structure.
> 
> **You need to extract the following high-dimensional information:**
> 1. `style`: Summarize the overall aesthetic style of the page (e.g., French Vintage, Y2K Pop, Cottagecore, Minimalist).
> 2. `dominant_colors`: Extract the 3-4 core dominant colors in the image, give them poetic names, and extract precise HEX values (e.g., `{"name": "Maiden Heart Pink", "hex": "#FF758F"}`).
> 3. `elements`: Break down specific sticker elements in the photo, name them, and provide detailed metadata annotation.
> 
> **Internal Structure Requirements for Elements:**
> - `name`: Specific descriptive name of the sticker/tape (e.g., Thursday Flying Tea Cat, Watercolor Heart Overlap Tape).
> - `layer`: Must be selected ONLY from these three options:
>   - `background`: Tapes or large textures used for the base layer.
>   - `accent`: Specific illustrations or large stickers serving as the visual focal point.
>   - `meta`: Functional elements like date tags, weekday stamps, memo boxes, or tiny decorative text.
> - `hex_color`: The representative HEX color value of this element.
> - `context_tags`: Assign about 3 emotional and scenic tags (e.g., ["Weekend Party", "Late Night Reading", "Healing"]).
> - `matches_with`: Recommend which other stickers IN THIS PHOTO pair well with it.
> 
> **Please strictly output in the following JSON format and DO NOT include any extra Markdown explanatory text:**
> ```json
> {
>   "P01": {
>     "style": "...",
>     "dominant_colors": [
>       {"name": "...", "hex": "..."}
>     ],
>     "elements": [
>       {
>         "name": "...",
>         "layer": "accent",
>         "hex_color": "...",
>         "context_tags": ["..."],
>         "matches_with": ["..."]
>       }
>     ]
>   }
> }
> ```

## 💾 Step 4: Seal into the Vault
1. The AI will generate highly rigorous and aesthetically pleasing JSON code for you.
2. In the root directory of your Dual-Star Journal Engine project, locate the `sticker_vault.json` file (create one if it doesn't exist).
3. Paste the generated code into it.
4. If you have multiple pages of stickers, simply change the top-level key `P01` to `P02`, `P03` sequentially, and append them to the JSON file.

**🎉 Congratulations! Your Cyber Sticker Vault is now established!**
Tonight, when you manually flip the page to trigger the Side B print, the engine's main brain will dive into this vault and push the most perfect color and layer layout suggestions to you!