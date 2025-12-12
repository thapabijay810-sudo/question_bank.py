import random

def load_question_bank(file_path):
    """Reads the question bank file and returns a list of (question, answer) pairs."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
        
        # Pair questions and answers (question on even index, answer on odd index)
        question_answer_pairs = []
        for i in range(0, len(lines), 2):
            if i + 1 < len(lines):  # Ensure there's an answer for each question
                question_answer_pairs.append((lines[i], lines[i+1]))
        return question_answer_pairs
    except FileNotFoundError:
        print("Error: The file path provided does not exist.")
        return None


def create_exam(question_bank, num_questions, output_file, professor_name):
    """Randomly selects questions and saves them into the output file."""
    if num_questions > len(question_bank):
        print(f"Only {len(question_bank)} questions available. Adjusting to that number.")
        num_questions = len(question_bank)
    
    selected_pairs = random.sample(question_bank, num_questions)
    
    with open(output_file, "w", encoding="utf-8") as f:
        for idx, (q, a) in enumerate(selected_pairs, start=1):
            f.write(f"Q{idx}: {q}\n")
            f.write(f"Answer: {a}\n\n")
    
    print(f"Congratulations Professor {professor_name}. Your exam is created and saved in {output_file}.")


def professor_assistant():
    print("Welcome to professor assistant version 1.0.")
    professor_name = input("Please Enter Your Name: ").strip()
    print(f"Hello Professor {professor_name}, I am here to help you create exams from a question bank.")
    
    while True:
        choice = input("Do you want me to help you create an exam (Yes to proceed | No to quit the program)? ").strip().lower()
        
        if choice == "no":
            print(f"Thank you Professor {professor_name}. Have a good day!")
            break
        elif choice == "yes":
            file_path = input("Please Enter the Path to the Question Bank: ").strip()
            question_bank = load_question_bank(file_path)
            
            if not question_bank:
                continue
            
            print("Yes, indeed the path you provided includes questions and answers.")
            try:
                num_questions = int(input("How many question-answer pairs do you want to include in your exam? ").strip())
            except ValueError:
                print("Invalid number. Please try again.")
                continue
            
            output_file = input("Where do you want to save your exam? ").strip()
            create_exam(question_bank, num_questions, output_file, professor_name)
        else:
            print("Invalid input. Please type Yes or No.")


if __name__ == "__main__":
    professor_assistant()
    