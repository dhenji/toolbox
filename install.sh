#!/usr/bin/env bash

set -uo pipefail

INSTALLATION_DIR="$HOME/.toolbox"
INSTALLED_BIN_DIR="$INSTALLATION_DIR/bin"

INSTALLATION_CREATED=0

resolve_script_dir() {
    local script_dir

    if ! script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"; then
        echo "Error: Unable to determine script directory." >&2
        return 1
    fi

    SCRIPT_DIR="$script_dir"
}

validate_installation() {
    local dir

    # Ensure installation directory doesn't already exist.
    if [[ -e "$INSTALLATION_DIR" || -L "$INSTALLATION_DIR" ]]; then
        echo "Error: Installation directory ($INSTALLATION_DIR) already exists." >&2
        return 1
    fi

    # Validate source directories.
    for dir in "$SCRIPT_DIR/bin" "$SCRIPT_DIR/lib"; do
        if [[ ! -d "$dir" ]]; then
            echo "Error: Required directory not found: $dir" >&2
            return 1
        fi
    done
}

install_files() {
    # Create installation directory.
    if ! mkdir -- "$INSTALLATION_DIR"; then
        echo "Error: Failed to create installation directory ($INSTALLATION_DIR)." >&2
        return 1
    fi

    INSTALLATION_CREATED=1

    # Copy installation files.
    if ! cp -r -- "$SCRIPT_DIR/lib" "$SCRIPT_DIR/bin" "$INSTALLATION_DIR"; then
        echo "Error: Failed to copy installation files." >&2
        return 1
    fi
}

set_permissions() {
    # Add executable permission to every file inside the bin directory.
    if ! find "$INSTALLED_BIN_DIR" -type f -exec chmod +x {} +; then
        echo "Error: Failed to set executable permissions." >&2
        return 1
    fi
}

show_instructions() {
    echo "Installation complete."
    echo
    echo "To use the installed tools, add the following line to your ~/.bashrc:"
    echo
    echo "export PATH=\"$INSTALLED_BIN_DIR:\$PATH\""
    echo
    echo "Then reload your shell configuration using:"
    echo
    echo "source ~/.bashrc"
}

cleanup() {
    local status=$?
    trap - EXIT

    if ((status == 0)); then
        return 0
    fi

    echo "Installation failed. Cleaning up..." >&2

    if ((INSTALLATION_CREATED)); then
        if ! rm -rf -- "$INSTALLATION_DIR"; then
            echo "Warning: Failed to remove $INSTALLATION_DIR." >&2
        fi
    fi

    return "$status"
}

main() {
    trap cleanup EXIT

    resolve_script_dir || return 1
    validate_installation || return 1
    install_files || return 1
    set_permissions || return 1

    show_instructions
}

main "$@"
