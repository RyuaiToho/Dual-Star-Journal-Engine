import requests
import logging
import json
from .base import BaseNotifier

logger = logging.getLogger(__name__)

class LarkNotifier(BaseNotifier):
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