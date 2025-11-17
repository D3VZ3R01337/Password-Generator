# Advanced Password Generator & Mutator

A comprehensive password security toolkit with both **CLI (Command Line Interface)** and **GUI (Graphical User Interface)** versions.

## 🚀 Features

### Both CLI & GUI Versions
- **Password Mutator**: Generate intelligent variations of base passwords
- **Random Generator**: Create secure random passwords
- **Strength Analysis**: Entropy calculation and strength ratings
- **Export Results**: Save variations and analysis to files
- **Security First**: No implicit logging or storage

### Password Mutations Include
- **Case Variations**: Different letter cases (UPPER, lower, Capitalized, aLtErNaTiNg)
- **Common Appendages**: Years, symbols, numbers (2024, !, 123, etc.)

### Strength Ratings
- **WEAK**: < 40 bits entropy - Easily crackable
- **MEDIUM**: 40-60 bits entropy - Moderate security  
- **STRONG**: > 60 bits entropy - Good security

## 📁 Project Structure

```
Password Generator/
├── cli/                    # Command Line Interface
│   ├── generate_passwords.py
│   └── requirements.txt
├── gui/                    # Graphical User Interface
│   ├── password_generator_gui.py
│   └── requirements.txt
└── password_generator/     # Legacy original files (can be removed)
    ├── README.md
    └── requirements.txt
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### CLI Version
```bash
cd cli
pip install -r requirements.txt
```

### GUI Version
```bash
cd gui
pip install -r requirements.txt
```

## 🎯 Usage

### 🚀 Quick Start - Launcher (Recommended)
```bash
# Run the launcher to choose GUI or CLI
python launcher.py
```

**Launcher Options:**
1. **GUI Version** - Full-featured graphical interface
2. **CLI Version** - Command line interface  
3. **Install Dependencies** - Setup required packages
4. **Exit**

### GUI Version (Graphical Interface)

**Launch the GUI:**
```bash
cd gui
python password_generator_gui.py
```

**Features:**
- **Tabbed Interface**: Separate tabs for mutator, generator, and help
- **Password Visibility Toggle**: Show/hide password input
- **Real-time Strength Analysis**: Instant feedback on password strength
- **Export Results**: Save all variations to text files
- **Random Password Generator**: Create secure passwords with customizable criteria
- **Clipboard Integration**: Copy generated passwords to clipboard

**Interactive Mode:**
```bash
cd cli
python generate_passwords.py
```

**Command Line Arguments:**
```bash
# Generate variations for a base password
python generate_passwords.py --password "MyPassword123" --max-per-category 50 --save results.txt

# See all options
python generate_passwords.py --help
```

**Options:**
- `--password`: Provide base password via CLI (optional, will prompt if not provided)
- `--max-per-category`: Limit number of outputs per category (default: 100)
- `--save`: Save results to specified text file

### GUI Version (Graphical Interface)

**Launch the GUI:**
```bash
cd gui
python password_generator_gui.py
```

**Features:**
- **Tabbed Interface**: Separate tabs for mutator, generator, and help
- **Password Visibility Toggle**: Show/hide password input
- **Real-time Strength Analysis**: Instant feedback on password strength
- **Export Results**: Save all variations to text files
- **Random Password Generator**: Create secure passwords with customizable criteria
- **Clipboard Integration**: Copy generated passwords to clipboard

## 🔒 Security Notes

⚠️ **Important Security Considerations:**
- **Never** use personal information in passwords
- **Never** use the same password across multiple accounts
- Generated passwords are **not stored** unless you explicitly save them
- This tool is for **educational and testing purposes**
- Consider using a **password manager** for storing passwords
- **Entropy estimates** are heuristic and for guidance only

## 🎨 GUI Features

### Password Mutator Tab
- Secure password input with visibility toggle
- Adjustable variation limits per category
- Categorized results in separate tabs
- One-click result saving

### Random Generator Tab  
- Customizable password length (8-32 characters)
- Selectable character sets (uppercase, lowercase, digits, symbols)
- Instant strength and entropy display
- Clipboard copy functionality

### Help Tab
- Comprehensive usage instructions
- Security best practices
- Strength rating explanations
- Category descriptions

## 🧪 Examples

### CLI Example
```bash
# Generate variations for "Test2024!"
python generate_passwords.py --password "Test2024!" --max-per-category 25

# Save results to file
python generate_passwords.py --password "MySecurePass" --save my_variations.txt
```

### GUI Example
1. Launch: `python password_generator_gui.py`
2. Go to "Random Generator" tab
3. Set length to 16, enable all character sets
4. Click "Generate Password"
5. Copy to clipboard for use

## 🛡️ Security Disclaimer

This tool is designed for **educational purposes** and **password testing**. While we implement security best practices:

- **No tool can guarantee password security**
- **Entropy calculations are estimates**
- **Always follow your organization's password policies**
- **Use password managers for critical accounts**
- **Never share generated passwords**

## 🤝 Contributing

Feel free to contribute improvements:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test both CLI and GUI versions
5. Submit a pull request

## 📄 License

This project is open source. Use responsibly and in accordance with applicable laws and regulations.

---

**Remember**: Strong password security is just one layer of defense. Always enable **two-factor authentication** when available!
