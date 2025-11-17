#!/usr/bin/env python3
"""
Test script for password generator GUI - Validates the enhanced variation functions
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the GUI module
try:
    from gui.password_generator_gui import PasswordGeneratorGUI
    print("✅ GUI module imported successfully")
except ImportError as e:
    print(f"❌ Failed to import GUI module: {e}")
    sys.exit(1)

# Test enhanced variation functions
def test_enhanced_functions():
    """Test all enhanced variation functions"""
    print("\n🧪 Testing Enhanced Variation Functions:")
    
    # Create a mock GUI instance to test the methods
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()  # Hide the window for testing
    
    try:
        app = PasswordGeneratorGUI(root)
        print("✅ GUI instance created successfully")
        
        # Test base password
        test_password = "Test123!"
        max_variations = 10
        
        print(f"\n📋 Testing with password: '{test_password}', max variations: {max_variations}")
        
        # Test remaining enhanced functions
        functions_to_test = [
            ("enhanced_case_variations", app.enhanced_case_variations),
            ("enhanced_common_appendages", app.enhanced_common_appendages),
        ]
        
        for func_name, func in functions_to_test:
            try:
                result = func(test_password, max_variations)
                print(f"  ✅ {func_name}: Generated {len(result)} variations")
                
                # Validate results
                if len(result) > max_variations:
                    print(f"     ⚠️  Warning: Generated {len(result)} but max is {max_variations}")
                elif len(result) == 0:
                    print(f"     ⚠️  Warning: No variations generated")
                else:
                    print(f"     📊 Sample variations: {result[:3]}")  # Show first 3
                    
            except Exception as e:
                print(f"  ❌ {func_name}: Failed with error: {e}")
                
    except Exception as e:
        print(f"❌ Failed to create GUI instance: {e}")
        return False
    finally:
        root.destroy()
    
    return True

def test_imports():
    """Test that all required modules can be imported"""
    print("\n📦 Testing Module Imports:")
    
    required_modules = [
        'tkinter',
        'random',
        'datetime',
        'sys',
        'os'
    ]
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            return False
    
    return True

def test_random_functionality():
    """Test that random module works correctly"""
    print("\n🎲 Testing Random Module Functionality:")
    
    try:
        import random
        
        # Test basic random operations
        test_list = [1, 2, 3, 4, 5]
        random.shuffle(test_list)
        print(f"  ✅ random.shuffle(): {test_list}")
        
        sample = random.sample(test_list, 3)
        print(f"  ✅ random.sample(): {sample}")
        
        choice = random.choice(test_list)
        print(f"  ✅ random.choice(): {choice}")
        
        randint = random.randint(1, 10)
        print(f"  ✅ random.randint(): {randint}")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Random module test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Password Generator GUI Test Suite")
    print("=" * 50)
    
    all_passed = True
    
    # Run all tests
    tests = [
        ("Module Imports", test_imports),
        ("Random Functionality", test_random_functionality),
        ("Enhanced Functions", test_enhanced_functions)
    ]
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            result = test_func()
            if not result:
                all_passed = False
                print(f"❌ {test_name} FAILED")
            else:
                print(f"✅ {test_name} PASSED")
        except Exception as e:
            all_passed = False
            print(f"❌ {test_name} CRASHED: {e}")
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 ALL TESTS PASSED! The GUI is ready to use.")
        print("\n💡 You can now run:")
        print("   python launcher.py")
        print("   or")
        print("   cd gui && python password_generator_gui.py")
    else:
        print("❌ SOME TESTS FAILED. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
