import json
import time
import os

def load_questions(filename):
    with open(filename, "r") as f:
        return json.load(f)

def run_quiz(questions):
    score = 0
    total = len(questions)
    
    print("\n=== Quiz Started! ===")
    print(f"Total questions: {total}\n")
    time.sleep(1)

    for i, q in enumerate(questions, 1):
        print(f"Question {i}/{total}")
        print(f"{q['question']}\n")
        
        for j, option in enumerate(q['options'], 1):
            print(f"  {j}. {option}")
        
        start = time.time()
        answer = input("\nYour answer (1-4): ").strip()
        elapsed = round(time.time() - start, 1)

        if answer.isdigit() and int(answer) == q['answer']:
            print(f"✓ Correct! ({elapsed}s)\n")
            score += 1
        else:
            correct_option = q['options'][q['answer'] - 1]
            print(f"✗ Wrong. Correct answer: {correct_option} ({elapsed}s)\n")
        
        time.sleep(0.5)

    return score, total

def show_results(score, total):
    percentage = (score / total) * 100
    print("=" * 40)
    print(f"Quiz Complete!")
    print(f"Score: {score}/{total} ({percentage:.1f}%)")
    
    if percentage >= 80:
        print("Excellent work!")
    elif percentage >= 60:
        print("Good job!")
    elif percentage >= 40:
        print("Keep practicing!")
    else:
        print("Better luck next time!")
    print("=" * 40)

def main():
    print("=== Text-Based Quiz Game ===\n")
    print("Available quiz files:")
    
    files = [f for f in os.listdir(".") if f.endswith(".json")]
    
    if not files:
        print("No quiz files found. Make sure questions.json is in the same folder.")
        return
    
    for i, f in enumerate(files, 1):
        print(f"  {i}. {f}")
    
    choice = input("\nSelect quiz file (number): ").strip()
    
    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(files):
        print("Invalid choice.")
        return
    
    filename = files[int(choice) - 1]
    
    try:
        questions = load_questions(filename)
    except:
        print("Could not load quiz file.")
        return
    
    score, total = run_quiz(questions)
    show_results(score, total)

if __name__ == "__main__":
    main()