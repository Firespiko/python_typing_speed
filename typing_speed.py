#!/usr/bin/env python3
import time
import sys
import random
from datetime import datetime

class TypingSpeedTest:
    def __init__(self):
        self.keystrokes = 0
        self.start_time = None
        self.running = False
        
    def get_sample_text(self):
        texts = [
            "The quick brown fox jumps over the lazy dog.",
            "Pack my box with five dozen liquor jugs.",
            "How vexingly quick daft zebras jump!",
            "The five boxing wizards jump quickly.",
            "Sphinx of black quartz, judge my vow."
        ]
        return random.choice(texts)
    
    def run_test(self):
        print("Typing Speed Test")
        print("=" * 50)
        print("Type the following text as fast as you can:")
        print()
        
        sample_text = self.get_sample_text()
        print(f'"{sample_text}"')
        print()
        
        input("Press Enter when ready to start...")
        
        print("\nStart typing! Press Enter when done.")
        print("-" * 50)
        
        self.start_time = time.time()
        
        try:
            user_input = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nTest cancelled.")
            return
        
        end_time = time.time()
        
        # Calculate results
        total_time = end_time - self.start_time
        self.keystrokes = len(user_input)
        
        if total_time > 0:
            kpm = (self.keystrokes / total_time) * 60
            wpm = kpm / 5  # Average word is 5 characters
            
            # Calculate accuracy
            correct_chars = sum(1 for a, b in zip(user_input, sample_text) if a == b)
            accuracy = (correct_chars / len(sample_text)) * 100 if sample_text else 0
            
            print("\n" + "=" * 50)
            print("Final Results:")
            print(f"Total Keystrokes: {self.keystrokes}")
            print(f"Total Time: {total_time:.1f} seconds")
            print(f"Keystrokes Per Minute (KPM): {kpm:.1f}")
            print(f"Words Per Minute (WPM): {wpm:.1f}")
            print(f"Accuracy: {accuracy:.1f}%")
            
            # Speed classification
            if wpm < 20:
                print("Speed: Beginner")
            elif wpm < 35:
                print("Speed: Average")
            elif wpm < 50:
                print("Speed: Good")
            elif wpm < 70:
                print("Speed: Excellent")
            else:
                print("Speed: Professional")
            
            # Show comparison
            print(f"\nOriginal: {sample_text}")
            print(f"Your text: {user_input}")
    
    def run_timed_test(self):
        print("Timed Typing Test")
        print("=" * 50)
        print("Type continuously for 30 seconds.")
        print("Your speed will be measured in real-time.")
        print()
        
        input("Press Enter to start the 30-second test...")
        
        print("\nStart typing NOW! Press Enter when time is up.")
        print("-" * 50)
        
        self.start_time = time.time()
        self.keystrokes = 0
        
        try:
            user_input = input("> ")
            self.keystrokes = len(user_input)
        except (EOFError, KeyboardInterrupt):
            print("\nTest cancelled.")
            return
        
        end_time = time.time()
        actual_time = end_time - self.start_time
        
        if actual_time > 0:
            kpm = (self.keystrokes / actual_time) * 60
            wpm = kpm / 5
            
            print("\n" + "=" * 50)
            print("Final Results:")
            print(f"Total Keystrokes: {self.keystrokes}")
            print(f"Total Time: {actual_time:.1f} seconds")
            print(f"Keystrokes Per Minute (KPM): {kpm:.1f}")
            print(f"Words Per Minute (WPM): {wpm:.1f}")
            
            if wpm < 20:
                print("Speed: Beginner")
            elif wpm < 35:
                print("Speed: Average")
            elif wpm < 50:
                print("Speed: Good")
            elif wpm < 70:
                print("Speed: Excellent")
            else:
                print("Speed: Professional")

def main():
    test = TypingSpeedTest()
    
    while True:
        print("\nTyping Speed Test Menu")
        print("=" * 30)
        print("1. Text-based test")
        print("2. Timed test (30 seconds)")
        print("3. Exit")
        
        try:
            choice = input("\nSelect option (1-3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        
        if choice == '1':
            print()
            test.run_test()
        elif choice == '2':
            print()
            test.run_timed_test()
        elif choice == '3':
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid option. Please try again.")
        
        if choice in ['1', '2']:
            print("\n" + "=" * 50)
            try:
                again = input("Try another test? (y/n): ").lower().strip()
                if again != 'y':
                    break
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break
        
        print("\n" * 2)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nError: {e}")