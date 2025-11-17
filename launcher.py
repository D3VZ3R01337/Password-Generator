#!/usr/bin/env python3
"""
Password Generator Launcher - Easy launcher for both CLI and GUI versions
"""

import subprocess
import sys
import os

def main():
    print("🚀 Advanced Password Generator & Mutator")
    print("=" * 50)
    print("1. Launch GUI Version (Graphical Interface)")
    print("2. Launch CLI Version (Command Line)")
    print("3. Install Dependencies")
    print("4. Exit")
    print("=" * 50)
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == "1":
        print("\n🖥️  Launching GUI Version...")
        gui_path = os.path.join("gui", "password_generator_gui.py")
        if os.path.exists(gui_path):
            subprocess.run([sys.executable, gui_path])
        else:
            print("❌ GUI file not found!")
    
    elif choice == "2":
        print("\n💻 Launching CLI Version...")
        cli_path = os.path.join("cli", "generate_passwords.py")
        if os.path.exists(cli_path):
            subprocess.run([sys.executable, cli_path])
        else:
            print("❌ CLI file not found!")
    
    elif choice == "3":
        print("\n📦 Installing Dependencies...")
        print("Installing CLI dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "cli/requirements.txt"])
        print("\nInstalling GUI dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "gui/requirements.txt"])
        print("\n✅ Dependencies installed!")
    
    elif choice == "4":
        print("👋 Goodbye!")
        return
    
    else:
        print("❌ Invalid choice!")

if __name__ == "__main__":
    main()