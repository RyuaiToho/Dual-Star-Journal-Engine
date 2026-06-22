# core/renderer.py
import os
import tempfile
import pdfkit
import subprocess
import logging

logger = logging.getLogger(__name__)

class PhysicalRenderer:
    """🖨️ 双星手账 - 零重力物理渲染管线"""
    
    def __init__(self, wkhtmltopdf_path: str, printer_name: str):
        self.wkhtmltopdf_path = wkhtmltopdf_path
        self.printer_name = printer_name
        self.config = pdfkit.configuration(wkhtmltopdf=self.wkhtmltopdf_path)
        
        # 针对 A6 活页纸的极致排版参数
        self.pdf_options = {
            'page-width': '105mm',
            'page-height': '148mm',
            'margin-top': '0',
            'margin-right': '0',
            'margin-bottom': '0',
            'margin-left': '0',
            'encoding': "UTF-8",
            'no-outline': None,
            'disable-smart-shrinking': None
        }

    def render_and_print(self, html_content: str, side_name: str) -> bool:
        """将 HTML 渲染为 PDF 并推入物理打印机"""
        try:
            # 1. 渲染 PDF 到临时空间
            temp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
            temp_pdf.close()
            
            logger.info(f"🖨️ [{side_name}] 正在执行零重力渲染...")
            pdfkit.from_string(html_content, temp_pdf.name, configuration=self.config, options=self.pdf_options)
            
           # 2. 物理打印机降落
            logger.info(f"🖨️ [{side_name}] 通过 SumatraPDF 静默发送...")
            print_cmd = [
                r'C:\Tools\sumatra\SumatraPDF.exe', 
                '-print-to-default',          # 💥 绝杀：直接发给默认打印机，彻底避开名字拼写问题！
                '-print-settings', 'noscale', # 💥 恢复原版物理防缩放装甲！
                '-silent', 
                temp_pdf.name
            ]
            subprocess.run(print_cmd, check=True)
            
            logger.info(f"✅ [{side_name}] 已成功物理化！")
            
            # 清理星际垃圾
            os.unlink(temp_pdf.name)
            return True
            
        except Exception as e:
            logger.error(f"💥 渲染或打印管线崩溃: {e}")
            return False