# Todo CLI Application

A simple and efficient command-line interface (CLI) application for managing your daily tasks and to-dos.

## Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Commands](#commands)
- [Project Structure](#project-structure)
- [Development](#development)
- [Testing](#testing)
- [Contributing](#contributing)

## Features

- Add new tasks with descriptions
- View all tasks with status indicators
- Mark tasks as completed
- Delete tasks
- Rich terminal output for better user experience
- Persistent storage of tasks

## Prerequisites

- Python >= 3.13
- uv package manager (recommended)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd todo
```

2. Install the dependencies using uv:
```bash
uv sync
```

Or if you're using pip:
```bash
pip install -e .
```

## Usage

Once installed, run the application using:
```bash
todo
```

The application supports various commands to manage your tasks.

## Commands

- `todo add "Task description"` - Add a new task
- `todo list` - View all tasks with their status
- `todo complete <task_id>` - Mark a task as completed
- `todo delete <task_id>` - Remove a task
- `todo clear` - Clear all completed tasks
- `todo edit <task_id> "New description"` - Edit an existing task

Examples:
```bash
todo add "Buy groceries"
todo add "Finish project proposal"
todo list
todo complete 1
todo delete 2
```

## Project Structure

```
todo/
├── pyproject.toml          # Project metadata and dependencies
├── uv.lock                 # Lock file for uv package manager
├── README.md               # This file
├── src/                    # Source code
│   └── todo_app/           # Main application module
│       ├── __init__.py
│       └── cli.py          # CLI entry point
├── tests/                  # Test files (if exists)
└── .gitignore             # Git ignore rules
```

## Development

To set up the development environment:

1. Clone the repository
2. Install dependencies with `uv sync`
3. Activate the virtual environment: `source .venv/bin/activate` (on Unix/Mac) or `.venv\Scripts\activate` (on Windows)
4. Run the application in development mode: `todo`

## Testing

To run the test suite:
```bash
pytest
```

To run tests with coverage:
```bash
pytest --cov=todo_app
```

## Contributing

We welcome contributions! Here's how you can contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

Please make sure to update tests as appropriate and follow the existing code style.

## Built With

- [Python](https://www.python.org/) - Programming language
- [Typer](https://typer.tiangolo.com/) - Library for building CLI applications
- [Rich](https://rich.readthedocs.io/en/latest/) - Library for rich text and beautiful formatting in the terminal
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer and resolver

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Authors

- [Your Name Here] - Initial work

## Acknowledgments

- Thanks to all contributors who have helped improve this project
- Inspired by the need for a simple yet effective CLI task manager