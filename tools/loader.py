"""動態工具載入器 - Phase 4"""
import importlib
import inspect
import logging
import os
from typing import List, Callable

logger = logging.getLogger(__name__)
CUSTOM_TOOLS_DIR = "tools/custom_tools"

def load_custom_tools() -> List[Callable]:
    \"\"\"載入所有 custom_tools/*.py 中的 functions\"\"\"
    tools = []
    os.makedirs(CUSTOM_TOOLS_DIR, exist_ok=True)
    for filename in os.listdir(CUSTOM_TOOLS_DIR):
        if filename.endswith('.py') and not filename.startswith('_'):
            path = os.path.join(CUSTOM_TOOLS_DIR, filename)
            module_name = filename[:-3]
            spec = importlib.util.spec_from_file_location(module_name, path)
            if spec is None:
                continue
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            for name, obj in inspect.getmembers(module, inspect.isfunction):
                if not name.startswith('_'):
                    tools.append(obj)
                    logger.info(f"載入工具: {module_name}.{name}")
    return tools