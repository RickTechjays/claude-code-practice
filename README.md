# ClaudeCodeProject

A Python project scaffolded with Claude Code.

## Installation

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install the package with development dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

## Usage

```python
import src
# Your code here
```

## Development

### Running Tests

```bash
pytest
```

### Linting

```bash
ruff check .
```

### Formatting

```bash
ruff format .
```

## Project Structure

- `src/` - Source code
- `tests/` - Test files
- `docs/` - Documentation

## License

MIT
