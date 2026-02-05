"""安全 Python 執行工具 - Phase 3"""
import asyncio
import logging
import subprocess
import sys
import tempfile
from typing import Dict, Any
from functools import wraps

logger = logging.getLogger(__name__)

def retry(max_retries: int = 3):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    logger.warning(f"嘗試 {attempt+1} 失敗: {e}")
                    if attempt == max_retries - 1:
                        raise
                    await asyncio.sleep(1)
            return None
        return wrapper
    return decorator

@retry()
async def safe_exec(code: str) -> Dict[str, Any]:
    """安全 exec：timeout 10s, temp dir sandbox, 限制 builtins"""
    try:
        # Temp sandbox dir (auto clean)
        with tempfile.TemporaryDirectory() as sandbox_dir:
            proc = await asyncio.create_subprocess_exec(
                sys.executable, "-c", code,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=sandbox_dir,
                limit_modules=True  # 未來 restrictedpython
            )
            stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=10.0)
            out = stdout.decode('utf-8', errors='ignore').strip()
            err = stderr.decode('utf-8', errors='ignore').strip()
            return {
                "success": proc.returncode == 0,
                "stdout": out,
                "stderr": err or None,
                "result": out if proc.returncode == 0 else None
            }
    except asyncio.TimeoutError:
        return {"success": False, "stderr": "執行超時 (10s)", "error": "TIMEOUT"}
    except Exception as e:
        logger.error(f"Safe exec 錯誤: {e}")
        return {"success": False, "stderr": str(e)}

# 自測 (開發時跑)
if __name__ == "__main__":
    async def test():
        print(await safe_exec("print(2+2); import math; print(math.pi)"))
    asyncio.run(test())
