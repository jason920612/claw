"""xAI Grok 代理處理器 - Phase 2"""
import asyncio
import logging
from typing import NoReturn

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

import config
from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import web_search, x_search, code_execution
import tools.safe_exec

logger = logging.getLogger(__name__)
router = Router()

client = Client(api_key=config.XAI_API_KEY)
from tools.loader import load_custom_tools
tools = [web_search(), x_search(), code_execution(), tools.safe_exec.safe_exec] + load_custom_tools()  # Phase 4 動態

@router.message(F.text & ~Command("start", "help"))
async def ai_proxy(message: Message) -> NoReturn:
    """非指令訊息 → xAI agentic 回應"""
    try:
        chat = client.chat.create(
            model="grok-4-1-fast",
            tools=tools,
            include=["verbose_streaming", "inline_citations"],  # citations + streaming
            max_turns=5,  # 平衡速度/深度
        )
        chat.append(user(message.text))

        await message.answer("🤔 思考中...（使用工具搜尋）")

        is_thinking = True
        for response, chunk in chat.stream():
            # 即時 tool calls (log only)
            for tool_call in chunk.tool_calls:
                logger.info(f"Tool call: {tool_call.function.name} args: {tool_call.function.arguments}")
            
            if response.usage.reasoning_tokens and is_thinking:
                await message.edit_text("🤔 思考中... ({response.usage.reasoning_tokens} tokens)")
            
            if chunk.content:
                if is_thinking:
                    await message.answer("✅ 最終回應：")
                    is_thinking = False
                await message.answer(chunk.content, parse_mode="Markdown")

        # Citations
        citations = "\n".join(response.citations[:5])  # 前5個
        await message.answer(f"📚 引用來源：\n{citations}")
        logger.info(f"xAI 使用：reasoning {response.usage.reasoning_tokens}")
    except Exception as e:
        logger.error(f"xAI 錯誤：{e}")
        await message.answer("❌ API 錯誤，請稍後重試或檢查 .env XAI_API_KEY")