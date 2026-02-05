"""配置載入模組"""
import os
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

TELEGRAM_TOKEN: Optional[str] = os.getenv("TELEGRAM_TOKEN")
XAI_API_KEY: Optional[str] = os.getenv("XAI_API_KEY")

if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_TOKEN 未設定，請檢查 .env")

def validate_config() -> bool:
    """驗證必要配置"""
    required = [TELEGRAM_TOKEN, XAI_API_KEY]
    missing = [k for k in required if not k]
    if missing:
        raise ValueError(f"缺少配置: {missing}")
    return True
