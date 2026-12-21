# Toolbox

A collection of modular Python automation tools designed to simplify everyday tasks and system operations. Built with a centralized shared library, Toolbox provides reusable utilities and standalone command-line scripts in a consistent and extensible structure.

## Project Structure

```text
toolbox/
├── bin/
│   └── filesort
│
├── lib/
│   └── toolbox/
│       ├── __init__.py
│       ├── scripts/
│       └── shared/
│
├── LICENSE
└── README.md
```

### Directory Overview

| Directory/File         | Description                                                               |
| ---------------------- | ------------------------------------------------------------------------- |
| `bin/`                 | Executable entry points for individual automation tools.                  |
| `lib/toolbox/`         | Main Python package containing the toolbox modules.                       |
| `lib/toolbox/scripts/` | Implementations of individual automation tools.                           |
| `lib/toolbox/shared/`  | Reusable modules and utilities shared across multiple automation scripts. |
| `LICENSE`              | Contains the project's MIT License.                                       |
| `README.md`            | Provides project documentation, structure, and usage information.         |

## Available Tools

### FileSort

A file organization automation tool designed to sort and organize files based on predefined rules.

**Executable:**

```bash
bin/filesort
```

More tools and descriptions will be added as the toolbox expands.

## Architecture

Toolbox follows a modular architecture that separates executable entry points, automation implementations, and reusable functionality.

- **Entry points (`bin/`)** – Provide executable commands for users.
- **Automation scripts (`scripts/`)** – Contain the task-specific logic of each tool.
- **Shared modules (`shared/`)** – Provide common functionality that can be reused across multiple automation scripts.

This separation promotes code reusability, easier maintenance, and consistent development as additional tools are introduced.

## Installation

A user-level installation mechanism is planned for Toolbox.

The planned installation directory is:

```text
~/.toolbox/
├── bin/
└── lib/
    └── toolbox/
        ├── scripts/
        └── shared/
```

The planned installation process will:

1. Create the `~/.toolbox/` directory structure.
2. Copy the necessary executable files from the project's `bin/` directory.
3. Copy the Python package and its modules from `lib/`.
4. Add `~/.toolbox/bin` to the user's `PATH` through the appropriate shell configuration.

Once implemented, the tools will be accessible directly from the terminal without needing to navigate to the project directory.

## License

This project is licensed under the [MIT License](LICENSE).
