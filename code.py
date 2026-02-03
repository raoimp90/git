import subprocess
import os

def run_git_command(command):
    """Execute a git command and return the output."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout.strip()
    except Exception as e:
        return f"Error: {e}"

def git_status():
    """Check git status."""
    return run_git_command("git status")

def git_add(files="."):
    """Stage files for commit."""
    return run_git_command(f"git add {files}")

def git_commit(message):
    """Commit staged changes."""
    return run_git_command(f'git commit -m "{message}"')

def git_log():
    """View commit history."""
    return run_git_command("git log --oneline -5")

def git_branch():
    """List branches."""
    return run_git_command("git branch -a")

if __name__ == "__main__":
    print("Git Status:\n", git_status())
    print("\nBranches:\n", git_branch())
    print("\nRecent Commits:\n", git_log())