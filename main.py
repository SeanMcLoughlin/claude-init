#!/usr/bin/env python3
import json
from pathlib import Path


def get_default_settings():
    """Returns the default Claude Code settings.json schema with empty values."""
    return {
        "permissions": {
            "allow": [],
            "ask": [],
            "deny": [],
        },
    }


def main():
    """Create a .claude/settings.json file with the default Claude Code schema."""
    claude_dir = Path(".claude")
    settings_file = claude_dir / "settings.json"

    # Check if settings.json already exists
    if settings_file.exists():
        response = input(f"{settings_file} already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Aborted.")
            return

    # Create .claude directory if it doesn't exist
    claude_dir.mkdir(exist_ok=True)
    print(f"Created directory: {claude_dir}")

    # Generate default settings
    settings = get_default_settings()

    # Write settings.json with pretty formatting
    with open(settings_file, 'w') as f:
        json.dump(settings, f, indent=2)

    print(f"Created {settings_file}")


if __name__ == "__main__":
    main()
