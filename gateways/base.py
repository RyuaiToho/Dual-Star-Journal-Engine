from abc import ABC, abstractmethod

class BaseNotifier(ABC):
    """🛰️ 恒纪元星际通讯网关 - 基础协议"""
    
    @abstractmethod
    def send_message(self, message: str) -> bool:
        """发送纯文本或富文本消息"""
        pass
        
    @abstractmethod
    def send_image(self, image_path: str) -> bool:
        """发送图片（预留给未来的视觉推送）"""
        pass