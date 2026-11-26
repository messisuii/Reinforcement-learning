from groq import generate_response

def reinforcement_learning_activity():
    print("\n=== REINFORCEMENT LEARNING ACTIVITY ===\n")

    prompt = input("Enter a prompt for the AI model(e.g, Describe a lion): ")
    if not prompt:
        print("Please enter a prompt to run the activity")
        return

    initial_response = generate_response(prompt, temperature = 0.3, max_tokens = 512 )
    print(f"\nInitial AI Response: {initial_response}")

    try:
        rating = int(input("Rate the response from 1 (bad) to 5 (good): ")).strip()

        if rating < 1 or rating > 5:
            print("Invalid rating. Using 3")
            rating = 3
    except ValueError:
        print("Invalid rating.Using 3")
        rating = 3


    feedback = input("Provide feedback for improvement: ").strip()
    improved_response = f"{initial_response} (improved with your feedback): {feedback}"
    