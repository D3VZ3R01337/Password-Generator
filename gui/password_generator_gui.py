#!/usr/bin/env python3
"""
Password Generator GUI - A modern graphical interface for password generation and mutation
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import sys
import os
import random
from datetime import datetime
import threading

# Add parent directory to path to import the core functions
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cli.generate_passwords import (
    case_variations,
    common_appendages,
)


class PasswordGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator & Mutator")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        
        # Configure modern theme
        self.setup_theme()
        
        # Create main notebook (tabs)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs (removed Random Generator tab)
        self.create_mutator_tab()
        self.create_info_tab()
        
    def setup_theme(self):
        """Configure modern theme and colors"""
        self.colors = {
            'bg': '#f0f0f0',
            'fg': '#333333',
            'accent': '#007acc',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'weak': '#dc3545',
            'medium': '#ffc107',
            'strong': '#28a745'
        }
        
        # Configure ttk style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.root.configure(bg=self.colors['bg'])
        
    def create_mutator_tab(self):
        """Create the password mutator tab"""
        mutator_frame = ttk.Frame(self.notebook)
        self.notebook.add(mutator_frame, text="Password Mutator")
        
        # Input section
        input_frame = ttk.LabelFrame(mutator_frame, text="Base Password", padding=10)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(input_frame, text="Enter base password:").pack(anchor='w')
        self.base_password_var = tk.StringVar()
        self.password_entry = ttk.Entry(input_frame, textvariable=self.base_password_var, 
                                       show="*", width=40, font=('Arial', 12))
        self.password_entry.pack(fill='x', pady=5)
        
        # Show/hide password
        self.show_password_var = tk.BooleanVar()
        ttk.Checkbutton(input_frame, text="Show password", 
                         variable=self.show_password_var,
                         command=self.toggle_password_visibility).pack(anchor='w')
        
        # Settings section
        settings_frame = ttk.LabelFrame(mutator_frame, text="Settings", padding=10)
        settings_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(settings_frame, text="Max variations per category:").grid(row=0, column=0, sticky='w')
        self.max_variations_var = tk.IntVar(value=50)
        ttk.Spinbox(settings_frame, from_=10, to=200, textvariable=self.max_variations_var,
                   width=10).grid(row=0, column=1, padx=5)
        
        # Generate button
        button_frame = ttk.Frame(mutator_frame)
        button_frame.pack(fill='x', padx=10, pady=10)
        
        self.generate_button = ttk.Button(button_frame, text="Generate Variations",
                                         command=self.generate_variations_async,
                                         style='Accent.TButton')
        self.generate_button.pack(side='left', padx=5)
        
        self.clear_button = ttk.Button(button_frame, text="Clear Results",
                                      command=self.clear_results)
        self.clear_button.pack(side='left', padx=5)
        
        self.save_button = ttk.Button(button_frame, text="Save Results",
                                     command=self.save_results)
        self.save_button.pack(side='left', padx=5)

        # Status label for progress feedback
        self.status_var = tk.StringVar(value="")
        self.status_label = ttk.Label(button_frame, textvariable=self.status_var)
        self.status_label.pack(side='right', padx=5)
        
        # Results section
        results_frame = ttk.LabelFrame(mutator_frame, text="Results", padding=10)
        results_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create notebook for different result categories
        self.results_notebook = ttk.Notebook(results_frame)
        self.results_notebook.pack(fill='both', expand=True)
        
        # Will be populated with results
        self.result_texts = {}
        
    def create_info_tab(self):
        """Create information/help tab"""
        info_frame = ttk.Frame(self.notebook)
        self.notebook.add(info_frame, text="Help & Info")
        
        # Create scrolled text widget
        text_frame = ttk.Frame(info_frame)
        text_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        info_text = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, 
                                             font=('Arial', 10), padx=10, pady=10)
        info_text.pack(fill='both', expand=True)
        
        # Insert help text
        help_content = """
Advanced Password Generator & Mutator

FEATURES:
• Password Mutator: Generate variations of your base password
• Export Results: Save variations to text files

PASSWORD MUTATOR:
1. Enter a base password
2. Set maximum variations per category
3. Click "Generate Variations"
4. Browse results in different tabs

SECURITY NOTES:
• Never use personal information in passwords
• Use long, complex passwords when possible
• Different passwords for different accounts
• Consider using a password manager

STRENGTH RATINGS:
• WEAK: < 40 bits entropy - Easily crackable
• MEDIUM: 40-60 bits entropy - Moderate security
• STRONG: > 60 bits entropy - Good security

CATEGORIES:
• Case Variations: Different letter cases
• Common Appendages: Numbers, symbols, years
        """
        
        info_text.insert('1.0', help_content)
        info_text.configure(state='disabled')
        
    def toggle_password_visibility(self):
        """Toggle password visibility in entry field"""
        if self.show_password_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")
            
    def generate_variations_async(self):
        """Start generation in a background thread to avoid freezing the UI"""
        base_password = self.base_password_var.get()
        if not base_password:
            messagebox.showwarning("Input Required", "Please enter a base password.")
            return

        max_variations = self.max_variations_var.get()

        # Validate max_variations early
        if max_variations <= 0:
            messagebox.showwarning("Invalid Input", "Maximum variations must be greater than 0.")
            return
        if max_variations > 1000:
            messagebox.showwarning("Invalid Input", "Maximum variations cannot exceed 1000.")
            return

        # Clear existing results and show status
        self.clear_results()
        self.generate_button.configure(state='disabled')
        self.status_var.set("Generating… Please wait")

        def worker():
            try:
                # Compute and render each category sequentially, reporting progress
                items = [
                    ("Case Variations", self.enhanced_case_variations),
                    ("Common Appendages", self.enhanced_common_appendages),
                ]

                for idx, (name, func) in enumerate(items, start=1):
                    # Update status for current category
                    self.root.after(0, lambda n=name, i=idx, total=len(items): self.status_var.set(f"Generating {n} ({i}/{total})…"))
                    try:
                        variations = func(base_password, max_variations)
                    except Exception as cat_err:
                        variations = []
                        # Report category-specific error non-blockingly
                        self.root.after(0, lambda n=name, e=cat_err: messagebox.showwarning(
                            "Category Error", f"{n} failed: {str(e)}"))
                    # Render this category on the main thread
                    self.root.after(0, lambda n=name, vars=variations: self._render_category(base_password, n, vars, max_variations))

                # All categories scheduled; set status to rendering done
                self.root.after(0, lambda: self.status_var.set("Done."))
            except Exception as e:
                # Report errors on main thread
                self.root.after(0, lambda: messagebox.showerror(
                    "Error", f"An error occurred: {str(e)}\n\nError Type: {type(e).__name__}"))
            finally:
                # Re-enable button and clear status shortly after
                self.root.after(250, lambda: (self.generate_button.configure(state='normal'), self.status_var.set("")))

        threading.Thread(target=worker, daemon=True).start()

    def _compute_categories(self, base_password: str, max_variations: int) -> dict:
        """Compute variations for each category; runs off the main thread"""
        categories = {
            "Case Variations": self.enhanced_case_variations(base_password, max_variations),
            "Common Appendages": self.enhanced_common_appendages(base_password, max_variations),
        }
        return categories

    def _render_category(self, base_password: str, category: str, variations: list, max_variations: int):
        """Render a single category; runs on the main thread"""
        try:
            # Validate variations
            if not variations:
                variations = [base_password]  # Fallback to original password

            # Remove duplicates first
            variations = list(dict.fromkeys(variations))

            # Shuffle to get different results each time
            random.shuffle(variations)

            # Limit to max variations
            variations = variations[:max_variations]

            # Create frame for this category
            frame = ttk.Frame(self.results_notebook)
            self.results_notebook.add(frame, text=category)

            # Create text widget with scrollbar
            text_frame = ttk.Frame(frame)
            text_frame.pack(fill='both', expand=True, padx=5, pady=5)

            text_widget = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD,
                                                    font=('Consolas', 12), height=15)
            text_widget.pack(fill='both', expand=True)

            # Add ONLY the password variations - no headers, no entropy, no strength
            for variation in variations:
                text_widget.insert('end', f"{variation}\n")

            text_widget.configure(state='disabled')

            # Store reference
            self.result_texts[category] = text_widget
        except Exception as e:
            messagebox.showerror("Render Error", f"Could not render results: {str(e)}")
            
    def clear_results(self):
        """Clear all result tabs"""
        # Remove all tabs
        for tab in self.results_notebook.tabs():
            self.results_notebook.forget(tab)
        self.result_texts.clear()
    
    def enhanced_case_variations(self, base: str, max_var: int) -> list:
        """Enhanced case variations with more options"""
        # Get basic variations
        basic = case_variations(base)
        
        # Add more creative variations
        creative = []
        
        # First letter variations
        if len(base) > 1:
            creative.append(base[0].upper() + base[1:].lower())
            creative.append(base[0].lower() + base[1:].upper())
        
        # Last letter variations
        if len(base) > 2:
            creative.append(base[:-1].lower() + base[-1].upper())
            creative.append(base[:-1].upper() + base[-1].lower())
        
        # Word-based variations (if contains word boundaries)
        if len(base) > 4:
            # Camel case
            camel = ''.join(word.capitalize() for word in base.split())
            if camel != base:
                creative.append(camel)
            
            # Pascal case
            pascal = base.capitalize()
            if pascal != base:
                creative.append(pascal)
        
        # Combine and remove duplicates
        all_variations = list(set(basic + creative))
        
        # If we need more, create random mixed case variations safely (bounded attempts)
        target = min(max_var, 20)
        attempts = 0
        max_attempts = 200  # hard cap to avoid infinite loops when few/no letters
        while len(all_variations) < target and attempts < max_attempts:
            mixed = ''.join(
                random.choice([c.upper(), c.lower()]) if c.isalpha() else c
                for c in base
            )
            if mixed not in all_variations and mixed != base:
                all_variations.append(mixed)
            attempts += 1
        
        return all_variations[:max_var]
    
    
    
    
    def enhanced_common_appendages(self, base: str, max_var: int) -> list:
        """Enhanced common appendages with more options"""
        # Get basic appendages
        basic = common_appendages(base)
        
        # Additional appendages
        extra_tails = [
            '1', '12', '123', '1234', '12345', '123456', '1234567', '12345678', '123456789',
            '01', '02', '03', '04', '05', '06', '07', '08', '09', '10',
            '11', '22', '33', '44', '55', '66', '77', '88', '99', '00',
            '!!', '##', '$$', '%%', '^^', '&&', '**', '((', '))', '__',
            '!!!', '###', '$$$', '%%%', '^^^', '&&&', '***', '(((', ')))', '___',
            '.com', '.net', '.org', '.edu', '.gov',
            '2020', '2021', '2022', '2023', '2024', '2025', '2026', '2027', '2028', '2029',
            '1980', '1985', '1990', '1995', '2000', '2005', '2010', '2015', '2020'
        ]
        
        # Additional prefixes
        extra_prefixes = ['!', '@', '#', '$', '%', '^', '&', '*', '_', '+', '=', '~']
        
        creative = []
        
        # Add extra tail variations
        for tail in random.sample(extra_tails, min(len(extra_tails), max_var * 2)):
            creative.append(base + tail)
            creative.append(base + tail + '!')
        
        # Add extra prefix variations
        for prefix in random.sample(extra_prefixes, min(len(extra_prefixes), max_var)):
            creative.append(prefix + base)
            creative.append(prefix + base + '!')
        
        # Add year variations with more years
        current_year = datetime.now().year
        for year in range(current_year - 10, current_year + 2):
            creative.append(base + str(year))
            creative.append(base + str(year)[-2:])  # Last 2 digits
        
        # Combine and deduplicate
        all_variations = list(set(basic + creative))
        
        # Shuffle and limit
        random.shuffle(all_variations)
        return all_variations[:max_var]
        
    def save_results(self):
        """Save results to file - only passwords, no extra info"""
        if not self.result_texts:
            messagebox.showwarning("No Results", "No results to save. Generate variations first.")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    # Save only the passwords, no headers or analysis
                    for category, text_widget in self.result_texts.items():
                        content = text_widget.get('1.0', 'end-1c')
                        # Write only the password variations
                        f.write(content)
                        f.write("\n")
                        
                messagebox.showinfo("Saved", f"Results saved to {filename}")
            except Exception as e:
                messagebox.showerror("Save Error", f"Could not save file: {str(e)}")
                        
                messagebox.showinfo("Saved", f"Results saved to {filename}")
            except Exception as e:
                messagebox.showerror("Save Error", f"Could not save file: {str(e)}")


def main():
    """Main function"""
    root = tk.Tk()
    app = PasswordGeneratorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
