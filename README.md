# Password Generator

Comprehensive utility for generating password variations and assessing simple entropy. Provides both a desktop GUI (Tkinter) and a command-line interface (CLI). The project focuses on deterministic, transparent transformations to help evaluate password robustness. Current mutation categories include Case Variations and Common Appendages.

## Table of Contents

- Project Description
- File Structure
- Installation and Setup
- Usage
- Configuration Options
- Contribution Guidelines
- License

## Project Description

This project generates structured password variations to support evaluation workflows. It intentionally limits mutation categories to predictable, auditable transformations:

- Case Variations: Uppercase/lowercase permutations that preserve characters.
- Common Appendages: Common numerical or symbolic suffixes from an allowlist.

The application estimates simple entropy and classifies strength heuristically for convenience. This is not a cryptographic analysis tool.

## File Structure

```
Password Generator/
├── README.md
├── cli/
│   ├── __pycache__/
│   │   └── generate_passwords.cpython-310.pyc
│   ├── generate_passwords.py
│   └── requirements.txt
├── gui/
│   ├── __pycache__/
│   │   └── password_generator_gui.cpython-310.pyc
│   ├── password_generator_gui.py
│   └── requirements.txt
├── launcher.py
├── password_generator/
│   ├── README.md
│   └── requirements.txt
└── test_gui.py
```

### File Purpose Summary

- `README.md`: Primary project documentation.
- `cli/generate_passwords.py`: CLI entry point for generating variations, computing simple entropy, and printing categorized results.
- `cli/requirements.txt`: Minimal dependencies required for CLI usage.
- `gui/password_generator_gui.py`: Tkinter GUI application for interactive variation generation and inspection.
- `gui/requirements.txt`: Minimal dependencies required for the GUI.
- `launcher.py`: Convenience script to start either GUI or CLI based on environment or arguments.
- `password_generator/README.md`: Component-level documentation and notes for internal modules.
- `password_generator/requirements.txt`: Aggregate or shared dependency listing.
- `test_gui.py`: Basic tests verifying GUI-related variation generation and limits.

## Installation and Setup

Requirements:

- Python 3.10 or newer
- Windows, macOS, or Linux with Python available in `PATH`

Recommended isolated environment:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux (bash)
source .venv/bin/activate
```

Install dependencies for the GUI and CLI as needed:

```bash
# GUI dependencies
pip install -r gui/requirements.txt

# CLI dependencies
pip install -r cli/requirements.txt
```

## Usage

### GUI

Launch the desktop application:

```bash
python gui/password_generator_gui.py
```

Workflow:

- Enter a base password.
- Set the maximum number of variations per category.
- Generate variations and inspect categorized results in tabs.
- Copy results or save as needed.

### CLI

Generate variations for a base password via terminal:

```bash
python cli/generate_passwords.py --password "P@ssw0rd" --max-per-category 20
```

Optional output saving:

```bash
python cli/generate_passwords.py --password "Example" --max-per-category 50 --save "output.json"
```

### Launcher

Run the convenience launcher (if used in your workflow):

```bash
python launcher.py
```

## Configuration Options

CLI options (from `cli/generate_passwords.py`):

- `--password <string>`: Base password to mutate. Required.
- `--max-per-category <int>`: Upper bound on variations per category. Default varies by implementation.
- `--save <path>`: Optional path to save structured output (e.g., JSON).

GUI configuration:

- Base password field: Input for initial value.
- Max variations per category: Numeric limit applied per category.
- Category tabs: Case Variations, Common Appendages.

## Contribution Guidelines

1. Fork the repository.
2. Create a feature branch per change scope.
3. Make isolated, minimal changes consistent with existing style.
4. Add or update tests where applicable.
5. Ensure local execution succeeds for GUI and CLI.
6. Submit a pull request with a clear, technical description.

## License

No formal license file is currently included. Unless a license is added, rights are reserved by the authors. For reuse or distribution, add an appropriate open-source license or obtain permission from the maintainers.
