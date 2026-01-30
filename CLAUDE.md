# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/claude-code) when working with this codebase.

## Commands

- **Install**: `pip install -e ".[dev]"`
- **Test**: `pytest`
- **Lint**: `ruff check .`
- **Format**: `ruff format .`

## GitHub Workflow

- Branch naming: `feature/<slug>`
- Create PR: `gh pr create`
- Check PR: `gh pr checks`
- Comment on PR: `gh pr comment`

## Project Structure

```
ClaudeCodeProject/
├── src/              # Source code
├── tests/            # Test files
├── docs/
│   ├── ai/           # AI-readable documentation
│   └── features/     # Feature documentation
├── pyproject.toml    # Project configuration
└── README.md         # Project documentation
```

## Code Style

- Python 3.9+ compatible
- Formatted with ruff (88 char line length)
- Type hints encouraged
- Tests in `tests/` directory using pytest
