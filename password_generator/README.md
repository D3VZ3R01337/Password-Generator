# Password Generator & Mutator

An advanced password mutation and generation CLI that produces categorized variations, estimates entropy, rates strength, and optionally saves results.

## Features
- Accepts base password via CLI (`--password`) or interactive prompt.
- Generates variations:
  - Case alternations (upper/lower/capitalize/alternating)
  - Common appendages (numbers, years, symbols)
- Clear, color-coded categorized output with entropy and strength rating.
- Optionally saves results to a text file.
- Security-aware design: no implicit storage or logging; explicit save only.

## Installation
1. Ensure Python 3.8+
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Interactive:
```bash
python generate_passwords.py
```

CLI with base password:
```bash
python generate_passwords.py --password "BasePass" --max-per-category 100 --save results.txt
```

Options:
- `--password` Provide the base password via CLI
- `--max-per-category` Limit number of outputs per category (default: 100)
- `--save` Save results to a specified text file

Example:
```bash
python generate_passwords.py --password "Acme2024!" --save acme_variations.txt
```

## Security Disclaimer
- Do not use this tool to generate or test passwords containing sensitive or personal information.
- Generated passwords are printed to console; they are not stored unless you explicitly use `--save`.
- Entropy estimates are heuristic and for guidance only; they do not guarantee security.

## Contribution Guidelines
1. Fork the repository and create a feature branch.
2. Follow Python best practices; keep dependencies minimal.
3. Include tests or examples when adding new mutation strategies.
4. Open a pull request with a clear description and rationale.
