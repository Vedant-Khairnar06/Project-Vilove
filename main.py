from Brain.Miku_brain import MikuBrain

brain = MikuBrain()

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break
    
    response = brain.generate_response(user_input)

    print("\nMiku:", response)
    print()