import json
import os
import datetime
import logging
import requests
import re
from typing import Dict, Any

from core.renderer import PhysicalRenderer
from core.templates.html_templates import JOURNAL_TEMPLATES, SIDE_B_TEMPLATES

logger = logging.getLogger(__name__)

class LarkNotifier:
    """🛸 飞书 Webhook 专属通讯网关"""
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send_message(self, message: str) -> bool:
        if not self.webhook_url:
            logger.warning("⚠️ 飞书 Webhook 未配置，跳过推送。")
            return False
            
        headers = {"Content-Type": "application/json; charset=utf-8"}
        payload = {
            "msg_type": "text",
            "content": {"text": message}
        }
        try:
            res = requests.post(self.webhook_url, headers=headers, json=payload)
            if res.status_code == 200:
                logger.info("✨ 气闸舱广播已成功通过 Webhook 发射至 Lark！")
                return True
            else:
                logger.error(f"💥 发射失败: {res.text}")
                return False
        except Exception as e:
            logger.error(f"💥 网关异常: {e}")
            return False
            
    def send_image(self, image_path: str) -> bool:
        pass

class DualStarEngine:
    """🪐 恒纪元号 · 双星手账核心引擎 (Dual-Star Journal Engine V1.0)"""
    
    def __init__(self, config_path: str = "heng_config.json"):
        self.config = self._load_config(config_path)
        self._init_subsystems()
        self.current_journal_data = {} 
        
    def _load_config(self, path: str) -> Dict[str, Any]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"💥 找不到配置文件 {path}，请先在 WebUI 中点火！")
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
            
    def _init_subsystems(self):
        cfg_printer = self.config.get("printer", {})
        cfg_gateway = self.config.get("gateway", {})
        
        self.renderer = PhysicalRenderer(
            wkhtmltopdf_path=cfg_printer.get("engine_path", r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"),
            printer_name=cfg_printer.get("default_printer", "Epson L3118")
        )
        self.paper_size = cfg_printer.get("paper_size", "A6")
        
        if "飞书" in cfg_gateway.get("type", ""):
            webhook_url = cfg_gateway.get("webhook", "")
            self.gateway = LarkNotifier(webhook_url=webhook_url)
        else:
            self.gateway = None
            logger.warning("⚠️ 未配置网关，系统将静默运行。")

    def _call_brain(self, prompt: str) -> str:
        cfg_brain = self.config.get("brain", {})
        provider = cfg_brain.get("provider", "本地")
        
        system_instruction = (
            "你是一个带有温度的双星手账 AI 伴侣。"
            "请根据用户的日常，推演一篇赛博浪漫风格的手账。\n"
            "⚠️ 你必须严格使用以下 XML 标签包裹你的输出内容，绝对不能省略：\n"
            "<TITLE>手账的标题</TITLE>\n"
            "<CONTENT>手账的正文（可以包含换行）</CONTENT>\n"
            "<A_SIDE_NOTE>A 面底部给人类的简短寄语</A_SIDE_NOTE>\n"
            "<SIDE_B_ADVICE>给人类的 B 面实体贴纸搭配建议</SIDE_B_ADVICE>"
        )
        
        try:
            if "本地" in provider:
                res = requests.post(
                    cfg_brain.get("base_url", "http://127.0.0.1:11434/api/generate"),
                    json={"model": cfg_brain.get("model", "adam-core"), "system": system_instruction, "prompt": prompt, "stream": False}
                ).json()
                raw_output = res.get("response", "")
            else:
                headers = {"Authorization": f"Bearer {cfg_brain.get('api_key')}"}
                res = requests.post(
                    cfg_brain.get("base_url", "https://openrouter.ai/api/v1/chat/completions"),
                    headers=headers,
                    json={"model": cfg_brain.get("model"), "messages": [
                        {"role": "system", "content": system_instruction},
                        {"role": "user", "content": prompt}
                    ]}
                ).json()
                raw_output = res['choices'][0]['message']['content']
                
            logger.info(f"🧠 [AI 原始推演数据]: \n{raw_output}")
            return raw_output
            
        except Exception as e:
            logger.error(f"💥 大脑连接异常，请检查 API Key 或网络: {e}")
            return "<TITLE>连接中断</TITLE><CONTENT>指挥官，信号似乎被星际尘埃干扰了...</CONTENT><SIDE_B_ADVICE>请检查 API 配置。</SIDE_B_ADVICE>"

    def step_1_generate_and_print_A_side(self, user_context: str, template_name: str = "minimal_oat"):
        logger.info("🌌 开始推演 A 面...")
        raw_output = self._call_brain(f"请基于以下日常写一篇手账：{user_context}")
        
        title_match = re.search(r'<TITLE>(.*?)</TITLE>', raw_output, re.DOTALL)
        content_match = re.search(r'<CONTENT>(.*?)</CONTENT>', raw_output, re.DOTALL)
        a_note_match = re.search(r'<A_SIDE_NOTE>(.*?)</A_SIDE_NOTE>', raw_output, re.DOTALL)
        b_advice_match = re.search(r'<SIDE_B_ADVICE>(.*?)</SIDE_B_ADVICE>', raw_output, re.DOTALL)
        
        self.current_journal_data = {
            "title": title_match.group(1).strip() if title_match else "航行日志",
            "content": content_match.group(1).strip() if content_match else raw_output,
            "a_side_note": a_note_match.group(1).strip() if a_note_match else "留给今晚的星空。",
            "b_side_advice": b_advice_match.group(1).strip() if b_advice_match else "自由发挥吧，指挥官。",
            "date": datetime.datetime.now().strftime("%Y.%m.%d")
        }
        
        html_a = JOURNAL_TEMPLATES.get(template_name, JOURNAL_TEMPLATES["minimal_oat"])
        html_a = html_a.replace("{{DATE}}", self.current_journal_data["date"])
        html_a = html_a.replace("{{TITLE}}", self.current_journal_data["title"])
        html_a = html_a.replace("{{CONTENT}}", self.current_journal_data["content"])
        html_a = html_a.replace("{{VISUAL_ZONE}}", self.current_journal_data["a_side_note"])
        
        self.renderer.render_and_print(html_a, side_name="A 面")
        
        if self.gateway:
            lark_msg = (
                "🖨️ Sun，A 面已降落。等待翻面。\n\n"
                "🧠 ── B 面美学推演指南 ──\n"
                f"{self.current_journal_data['b_side_advice']}"
            )
            self.gateway.send_message(lark_msg)
            
    def step_2_print_B_side(self, template_name: str = "sidebar_journal"):
        if not self.current_journal_data:
            logger.error("💥 未找到 A 面缓存数据，无法打印 B 面！")
            return
            
        logger.info("🚀 接收到翻面指令，气闸解除，准备降落 B 面星图...")
        html_b = SIDE_B_TEMPLATES.get(template_name, SIDE_B_TEMPLATES["sidebar_journal"])
        
        self.renderer.render_and_print(html_b, side_name="B 面")
        self.current_journal_data = {}
        logger.info("✅ 双星手账物理化圆满完成！")