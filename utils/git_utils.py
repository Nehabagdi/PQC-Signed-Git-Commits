import subprocess
import os
from pathlib import Path


def get_repo_root(path=None):
    """Get git repository root directory."""
    try:
        if path is None:
            path = os.getcwd()
        result = subprocess.run(['git', 'rev-parse', '--show-toplevel'],
                              cwd=path,
                              capture_output=True,
                              text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception as e:
        print(f"Error getting repo root: {e}")
    return None


def get_current_commit_hash():
    """Get current commit hash."""
    try:
        result = subprocess.run(['git', 'rev-parse', 'HEAD'],
                              capture_output=True,
                              text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception as e:
        print(f"Error getting commit hash: {e}")
    return None


def get_commit_message(commit_hash=None):
    """Get commit message."""
    try:
        if commit_hash is None:
            commit_hash = 'HEAD'
        result = subprocess.run(['git', 'log', '-1', '--format=%B', commit_hash],
                              capture_output=True,
                              text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception as e:
        print(f"Error getting commit message: {e}")
    return None


def get_commit_data(commit_hash=None):
    """Get full commit data."""
    try:
        if commit_hash is None:
            commit_hash = 'HEAD'
        result = subprocess.run(['git', 'show', commit_hash],
                              capture_output=True,
                              text=True)
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception as e:
        print(f"Error getting commit data: {e}")
    return None


def is_git_repo(path=None):
    """Check if directory is a git repository."""
    try:
        if path is None:
            path = os.getcwd()
        result = subprocess.run(['git', 'rev-parse', '--git-dir'],
                              cwd=path,
                              capture_output=True,
                              text=True)
        return result.returncode == 0
    except Exception:
        return False
