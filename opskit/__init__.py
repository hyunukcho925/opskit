"""Shared stdlib-only helpers for local ops jobs: env, telegram, jev."""
import os
from pathlib import Path

# Headless `claude -p` jobs run on the automation-only seat (cs@) through its `claude setup-token` token. It is kept
# in a file instead of a user env var, which would override every Orca profile login (2026-11-10). Importing any
# opskit module puts it into os.environ so child `claude` processes inherit it.
_token = Path.home() / '.claude' / 'claude-oauth-token.txt'
if 'CLAUDE_CODE_OAUTH_TOKEN' not in os.environ and _token.is_file():
    os.environ['CLAUDE_CODE_OAUTH_TOKEN'] = _token.read_text(encoding='utf-8').strip()
