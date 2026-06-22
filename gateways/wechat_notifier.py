import logging
from .base import BaseNotifier

logger = logging.getLogger(__name__)

class WeChatNotifier(BaseNotifier):
    """🛸 企业微信/微信机器人通讯网关 (供社区或用户自行实现)"""
    
    def __init__(self, webhook_key: str):
        self.webhook_key = webhook_key
        self.base_url = f"https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key={self.webhook_key}"

    def send_message(self, message: str) -> bool:
        # TODO: 社区极客可在此处填入微信 Webhook 的 POST 请求逻辑
        logger.info(f"🚧 微信网关已触发 (待实现): 准备发送消息 -> {message[:20]}...")
        return True
        
    def send_image(self, image_path: str) -> bool:
        logger.info("🚧 微信网关图片推送待实现")
        return False