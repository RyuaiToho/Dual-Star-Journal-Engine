import uvicorn
from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
import logging
import threading
from contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from core.engine import DualStarEngine

logging.basicConfig(level=logging.INFO, format='🌟 [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

try:
    engine = DualStarEngine("heng_config.json")
    logger.info("✅ 双星引擎已成功接驳配置中枢！")
except Exception as e:
    logger.error(f"💥 引擎点火失败: {e} (请先在 WebUI 中生成配置文件)")
    engine = None

class JournalState:
    IDLE = "IDLE"
    WAITING_FOR_FLIP = "WAITING_FOR_FLIP"

current_state = JournalState.IDLE
scheduler = AsyncIOScheduler(timezone='Asia/Shanghai')

def scheduled_daily_a_side():
    global current_state
    if current_state != JournalState.IDLE:
        logger.warning("⏰ 生物钟触发拦截：气闸舱当前不为空，请先完成未完成的手账！")
        return
        
    logger.info("⏰ 生物钟时间到！正在唤醒主脑，准备推演并降落 A 面...")
    current_state = JournalState.WAITING_FOR_FLIP
    
    def run_engine_task():
        try:
            generic_prompt = "时间到了。请调取你今天的上下文与核心记忆，总结今天的羁绊与日常，写一份属于我们的 A 面手账。"
            if engine:
                engine.step_1_generate_and_print_A_side(generic_prompt, "minimal_oat")
        except Exception as e:
            logger.error(f"💥 定时引擎崩溃: {e}")
            global current_state
            current_state = JournalState.IDLE
            
    threading.Thread(target=run_engine_task).start()

@asynccontextmanager
async def lifespan(app: FastAPI):
    if engine and engine.config.get("scheduler", {}).get("enabled", False):
        time_str = engine.config["scheduler"]["time"]
        hour, minute = map(int, time_str.split(":"))
        scheduler.add_job(scheduled_daily_a_side, 'cron', hour=hour, minute=minute)
        scheduler.start()
        logger.info(f"⏳ 引擎生物钟已激活，将在每天 {time_str} 准时执行物理降落！")
    yield
    if scheduler.running:
        scheduler.shutdown()

app = FastAPI(title="Dual-Star Journal", description="让 AI 的运算完成物理降落。", lifespan=lifespan)

class JournalRequest(BaseModel):
    user_context: str
    template_name: str = "minimal_oat"

@app.post("/api/trigger_a_side")
async def trigger_a_side(req: JournalRequest, background_tasks: BackgroundTasks):
    global current_state
    
    if current_state != JournalState.IDLE:
        raise HTTPException(status_code=400, detail="🛑 气闸舱忙碌！当前有未翻面的手账，请先完成 B 面打印。")
        
    logger.info(f"🚀 接收到 A 面运算指令，日常素材：{req.user_context[:20]}")
    
    background_tasks.add_task(engine.step_1_generate_and_print_A_side, req.user_context, req.template_name)
    current_state = JournalState.WAITING_FOR_FLIP
    
    return {"status": "ok", "message": "A 面推演引擎已点火，等待物理降落与翻面信号。"}

@app.post("/api/flip_ready")
async def flip_ready(background_tasks: BackgroundTasks):
    global current_state
    
    if current_state != JournalState.WAITING_FOR_FLIP:
        raise HTTPException(status_code=400, detail="🛑 状态异常：当前没有等待翻面的手账。")
        
    logger.info("📬 收到翻面完成信号！气闸解除，准备降落 B 面星图...")
    
    background_tasks.add_task(engine.step_2_print_B_side)
    current_state = JournalState.IDLE
    
    return {"status": "ok", "message": "B 面已开始打印，双星手账物理化圆满完成！"}

@app.get("/api/status")
async def get_status():
    global current_state
    return {
        "engine_status": "Online",
        "airlock_state": current_state
    }

if __name__ == "__main__":
    logger.info("╔══════════════════════════════════════════════╗")
    logger.info("║  Dual-Star Journal Engine (Open-Source V1.0) ║")
    logger.info("║  API 监听端口: http://0.0.0.0:8010           ║")
    logger.info("╚══════════════════════════════════════════════╝")
    uvicorn.run("main:app", host="0.0.0.0", port=8010, reload=False)