
import csv
import string

def get_response(user_question):

    # Handle an empty question
    if not user_question.strip():
        return "abstain", "Please enter a valid question."

    # Clean the user's question
    clean_question = user_question.strip().lower().translate(
        str.maketrans("", "", string.punctuation)
    )

    # Read the practice dataset
    with open("practice-data-working-copy.csv", "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:

            # Clean the question stored in the CSV
            clean_csv_question = row["question"].strip().lower().translate(
                str.maketrans("", "", string.punctuation)
            )

            # Compare both questions
            if clean_question == clean_csv_question:

                action = row["expected_action"]
                answer = row["reference_answer"]

                if action == "answer":
                    return action, answer

                elif action == "route to support":
                    return action, answer

                elif action == "abstain":
                    return action, answer

    # No matching question found
    return "abstain", "No verified answer is available."


# Run the assistant
print("Support Knowledge Assistant")
question = input("Enter your question: ")

action, response = get_response(question)

print("Action:", action)
print("Response:", response)
