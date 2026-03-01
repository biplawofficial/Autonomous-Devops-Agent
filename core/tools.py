from typing import Dict, Callable

TOOLS : Dict[str, Callable] = {}

def register_tool(name: str):
    def decorator(func):
        TOOLS[name] = func
        return func
    return decorator