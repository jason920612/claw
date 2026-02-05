"""新增工具 handler - Phase 4"""
import asyncio
import logging
import os
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from tools.loader import CUSTOM_TOOLS_DIR
from tools.safe_exec import safe_exec

logger = logging.getLogger(__name__)
router = Router()

@router.message(Command("add_tool"))
async def cmd_add_tool(message: Message):
    code = message.text.replace('/add_tool ', '').strip()
    if not code:
        await message.answer("用法: /add_tool def func(params): return ...")
        return
    # 解析 func_name
    if 'def ' in code:
        func_name = code.split('def ')[1].split('(')[0]
    else:
        func_name = 'tool'
    path = os.path.join(CUSTOM_TOOLS_DIR, f"{func_name}.py")
    with open(path, 'w') as f:
        f.write(code + "\n")
    # 自測 (簡單呼叫)
    test_code = code + f"\nprint({func_name}(test=123))"
    test_res = await safe_exec(test_code)
    status = "✅ 成功" if test_res['success'] else "❌ 失敗"
    await message.answer(f"{status} 新增 {func_name}! 自測: {test_res['stdout'][:200]}")
    logger.info(f"新增: {path}")