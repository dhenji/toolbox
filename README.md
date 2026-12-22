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
├── install.sh
├── LICENSE
└── README.md
```

### Directory Overview

| Directory/File         | Description                                                                   |
| ---------------------- | ----------------------------------------------------------------------------- |
| `bin/`                 | Executable entry points for individual automation tools.                      |
| `lib/toolbox/`         | Main Python package containing the toolbox modules.                           |
| `lib/toolbox/scripts/` | Implementations of individual automation tools.                               |
| `lib/toolbox/shared/`  | Reusable modules and utilities shared across multiple automation scripts.     |
| `install.sh`           | Installation script that copies Toolbox files into the user's home directory. |
| `LICENSE`              | Contains the project's MIT License.                                           |
| `README.md`            | Provides project documentation, structure, and usage information.             |

## Available Tools

### FileSort

A file organization automation tool designed to sort and organize files based on predefined rules.

**Executable:**

```bash
filesort
```

More tools and descriptions will be added as the toolbox expands.

## Architecture

Toolbox follows a modular architecture that separates executable entry points, automation implementations, and reusable functionality.

- **Entry points (`bin/`)** – Provide executable commands for users.
- **Automation scripts (`scripts/`)** – Contain the task-specific logic of each tool.
- **Shared modules (`shared/`)** – Provide common functionality that can be reused across multiple automation scripts.

This separation promotes code reusability, easier maintenance, and consistent development as additional tools are introduced.

## Installation

Toolbox includes an installation script that automates the installation process into a user-level directory.

### Requirements

- Linux or another Unix-like environment.
- Bash shell.
- Standard utilities: `mkdir`, `cp`, `find`, `chmod`, and `rm`.
- Python 3 for running the Toolbox utilities.

### Running the Installer

Clone or download the repository, then navigate to its root directory.

Run the installation script:

```bash
bash install.sh
```

Alternatively, if the script has executable permissions:

```bash
./install.sh
```

### Installation Directory

The installer copies the necessary files into:

```text
~/.toolbox/
├── bin/
│   └── filesort
│
└── lib/
    └── toolbox/
        ├── __init__.py
        ├── scripts/
        └── shared/
```

The installation process performs the following operations:

1. Determines the location of the installation script.
2. Validates that the required `bin/` and `lib/` source directories exist.
3. Checks that `~/.toolbox/` does not already exist.
4. Creates the `~/.toolbox/` installation directory.
5. Copies the project's `bin/` and `lib/` directories into the installation directory.
6. Adds executable permissions to files inside `~/.toolbox/bin/`.
7. Displays instructions for configuring the user's `PATH`.

If an error occurs after the installation directory has been created, the installer attempts to remove the partially created installation directory.

**Note:** The installer does not overwrite an existing `~/.toolbox/` directory. Remove or back up an existing installation before running the installer again.

### Configure PATH

After installation, add the following line to your `~/.bashrc`:

```bash
export PATH="$HOME/.toolbox/bin:$PATH"
```

Reload your shell configuration:

```bash
source ~/.bashrc
```

You can now execute Toolbox utilities directly from your terminal:

```bash
filesort
```

## Uninstallation

To remove Toolbox from your system, delete its installation directory:

```bash
rm -rf "$HOME/.toolbox"
```

You may also remove the Toolbox PATH entry from your `~/.bashrc`:

```bash
export PATH="$HOME/.toolbox/bin:$PATH"
```

## License

This project is licensed under the [MIT License](LICENSE).
