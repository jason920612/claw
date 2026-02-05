"""Telegram AI 代理主程式 - Phase 1 基礎 Bot"""
import asyncio
import logging
from typing import NoReturn

import config
from aiogram import Bot, Dispatcher
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Router
import handlers.ai_proxy as ai_proxy  # Phase 2 xAI

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

async def on_startup() -> None:
    """啟動檢查"""
    config.validate_config()
    logger.info("Bot 啟動成功！")

async def on_shutdown() -> None:
    """關閉清理"""
    logger.info("Bot 關閉")

# Bot 實例
bot = Bot(token=config.TELEGRAM_TOKEN)
dp = Dispatcher()

# Phase 2: 包含 xAI router
dp.include_router(ai_proxy.router)

@dp.message(Command("start"))
async def cmd_start(message: Message) -> None:
    """ /start handler """
    await message.answer(
        "🤖 歡迎使用 Grok AI 代理！\\n"
        "/help - 查看指令\\n"
        "開始聊天吧～（Phase 1 測試 echo）"
    )

@dp.message(Command("help"))
async def cmd_help(message: Message) -> None:
    """ /help handler """
    help_text = """
可用指令：
/start - 啟動
/help - 此說明
（未來：/add_tool, /schedule 等）

測試：傳任何訊息會 echo 回來。
    """
    await message.answer(help_text)

@dp.message(lambda message: message.text is not None and message.text.strip())
async def echo_handler(message: Message) -> None:
    """簡單 echo（Phase 1 測試），忽略空訊息"""
    await message.answer(f"🔄 Echo: {message.text[:100]}")  # 限長防 spam

async def main() -> NoReturn:
    """主事件循環"""
    logger.info("啟動中...")
    try:
        await config.validate_config()
        await on_startup()
from scheduler import start_scheduler
await start_scheduler()
        # skip_updates 忽略啟動前訊息
        await dp.start_polling(bot, skip_updates=True)
    except Exception as e:
        logger.error(f"啟動失敗: {e}")
    finally:
        await bot.session.close()
        await on_shutdown()

if __name__ == "__main__":
    asyncio.run(main())
