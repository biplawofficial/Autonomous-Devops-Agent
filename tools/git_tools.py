import subprocess
from core.tools import register_tool


@register_tool("git_init")
def git_init(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "init"])


@register_tool("git_status")
def git_status(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "status"])


@register_tool("git_clone")
def git_clone(repo_url: str, dest: str):
    return subprocess.check_output(["git", "clone", repo_url, dest], timeout=120)


@register_tool("git_pull")
def git_pull(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "pull"], timeout=60)


@register_tool("git_push")
def git_push(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "push"], timeout=60)


# -------- STAGING --------

@register_tool("git_add")
def git_add(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "add", "."])


@register_tool("git_add_file")
def git_add_file(repo_path: str, file: str):
    return subprocess.check_output(["git", "-C", repo_path, "add", file])


# -------- COMMIT --------

@register_tool("git_commit")
def git_commit(repo_path: str, message: str):
    return subprocess.check_output(["git", "-C", repo_path, "commit", "-m", message])


# -------- BRANCHING --------

@register_tool("git_branch")
def git_branch(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "branch"])


@register_tool("git_checkout")
def git_checkout(repo_path: str, branch: str):
    return subprocess.check_output(["git", "-C", repo_path, "checkout", branch])


@register_tool("git_checkout_new")
def git_checkout_new(repo_path: str, branch: str):
    return subprocess.check_output(["git", "-C", repo_path, "checkout", "-b", branch])


@register_tool("git_merge")
def git_merge(repo_path: str, branch: str):
    return subprocess.check_output(["git", "-C", repo_path, "merge", branch])


# -------- REMOTE --------

@register_tool("git_remote_add")
def git_remote_add(repo_path: str, name: str, url: str):
    return subprocess.check_output(["git", "-C", repo_path, "remote", "add", name, url])


@register_tool("git_remote")
def git_remote(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "remote", "-v"])


# -------- LOGS --------

@register_tool("git_log")
def git_log(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "log", "--oneline", "-n", "10"])


# -------- RESET / CLEAN --------

@register_tool("git_reset_hard")
def git_reset_hard(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "reset", "--hard"])


@register_tool("git_clean")
def git_clean(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "clean", "-fd"])


# -------- DIFF --------

@register_tool("git_diff")
def git_diff(repo_path: str):
    return subprocess.check_output(["git", "-C", repo_path, "diff"])