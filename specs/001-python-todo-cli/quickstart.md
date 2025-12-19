# Quickstart Guide: Python Todo CLI App

## Setup

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd todo-app
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

### Add a new todo

```bash
python -m todo_app add "My new todo item"
```

### List all todos

```bash
python -m todo_app list
```

### Mark a todo as complete

```bash
python -m todo_app complete <todo_id>
```

### Remove a todo

```bash
python -m todo_app remove <todo_id>
```
