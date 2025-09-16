import random

def ask_question():
    a = random.randint(1, 12)
    b = random.randint(1, 12)
    correct_answer = a * b
    try:
        user_answer = int(input(f"What is {a} x {b}? "))
        if user_answer == correct_answer:
            print("✅ Correct!")
            return True
        else:
            print(f"❌ Incorrect. The right answer is {correct_answer}.")
            return False
    except ValueError:
        print("❌ Please enter a number.")
        return False

def play_game(rounds=5):
    print("🧠 Welcome to the Times Table Game!")
    score = 0
    for i in range(rounds):
        print(f"\nQuestion {i + 1} of {rounds}:")
        if ask_question():
            score += 1
    print(f"\n🎯 Game Over! Your score: {score} / {rounds}")

if __name__ == "__main__":
    play_game()
