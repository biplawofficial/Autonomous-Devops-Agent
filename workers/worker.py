from core.queue import job_queue
from db.store import update_job
from agent.llm import decide
import asyncio
from core.tools import TOOLS

import tools.git_tools
async def worker_loop():
    while True:
        job_id, query = await job_queue.get()
        update_job(job_id, status="Running")
        try:
            decision = await asyncio.to_thread(decide, query)

            tool_name = decision.get("tool")
            args = decision.get("args")
            tool = TOOLS.get(tool_name)
            if not tool:
                raise ValueError(f"Tool {tool_name} not found")
                
            if not isinstance(args, dict):
                args = {}

            import inspect
            sig = inspect.signature(tool)
            if "repo_path" in sig.parameters and "repo_path" not in args:
                args["repo_path"] = "./"
                
            result = await asyncio.to_thread(tool, **args)
            
            if isinstance(result, bytes):
                result = result.decode("utf-8", errors="replace")
                
            print(result)
            update_job(job_id, status="Completed", result=result)
        except Exception as e:
            update_job(job_id, status="Failed", result=str(e))
        finally:
            job_queue.task_done()
            