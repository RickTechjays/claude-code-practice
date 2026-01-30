# Code Structure

## Directory Layout

```
ClaudeCodeProject/
├── src/                    # Source code package
│   └── __init__.py         # Package initialization
├── tests/                  # Test files
│   ├── __init__.py         # Test package initialization
│   └── test_sanity.py      # Sanity tests
├── docs/                   # Documentation
│   ├── ai/                 # AI-readable documentation
│   └── features/           # Feature documentation
├── pyproject.toml          # Project configuration
├── README.md               # Project documentation
├── CLAUDE.md               # AI assistant reference
└── .gitignore              # Git ignore patterns
```

## Module Overview

### src/

Main source code package. Add modules here as the project grows.

### tests/

Test files following pytest conventions. Test files are prefixed with `test_`.

## Naming Conventions

- **Modules**: lowercase with underscores (`my_module.py`)
- **Classes**: PascalCase (`MyClass`)
- **Functions**: lowercase with underscores (`my_function`)
- **Constants**: UPPERCASE with underscores (`MY_CONSTANT`)
