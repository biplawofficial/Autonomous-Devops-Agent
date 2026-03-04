import requests
import json
from typing import Dict

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gpt-oss:120b-cloud"
# MODEL = "llama3.1"

SYSTEM = """You choose a tool and arguments.
Return ONLY JSON:
{"tool": "<name>", "args": { ... }}

available tools:
- git_remote_add(repo_path: str, name: str, url: str)
- git_init(repo_path: str)
- git_clone(repo_url: str, dest: str)
- git_status(repo_path: str)
- git_add(repo_path: str)
- git_commit(repo_path: str, message: str)
- git_push(repo_path: str)
- git_pull(repo_path: str)
- git_branch(repo_path: str)
- git_checkout(repo_path: str, branch: str)
- git_merge(repo_path: str, branch: str)

Rules:
- If repo_path not provided, use "./"
- Output ONLY valid JSON
"""

def decide(query: str) -> Dict:
    prompt = f"System: {SYSTEM}, Query: {query}, give me the json tools output"
    resp = requests.post(OLLAMA_URL, json={
        "model":MODEL,
        "prompt":prompt,
        "stream":False,
        "format":"json"
    })

    data = resp.json()
    text = data.get("response","").strip()


    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"Bad LLM output: {text}")
    print(text[start:end])
    return json.loads(text[start:end])

