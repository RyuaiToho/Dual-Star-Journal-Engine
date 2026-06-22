import logging
from .base import BaseNotifier

logger = logging.getLogger(__name__)

class TelegramNotifier(BaseNotifier):
    """🛸 Telegram Bot 通讯网关 (供社区或用户自行实现)"""
    
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"

    def send_message(self, message: str) -> bool:
        # TODO: 社区极客可在此处填入 TG Bot 的请求逻辑
        logger.info(f"🚧 TG 网关已触发 (待实现): 准备发送消息 -> {message[:20]}...")
        return True
        
    def send_image(self, image_path: str) -> bool:
        logger.info("🚧 TG 网关图片推送待实现")
        return False