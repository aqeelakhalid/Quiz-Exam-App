class Question:
    def __init__(self, text, answer):
        self.text = text
        self.answer = answer

    def check_answer(self, user_answer):
        return user_answer.strip().lower() == self.answer.lower()


class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def run(self):
        print("===================================")
        print("          QUIZ / EXAM APP")
        print("===================================")

        for number, question in enumerate(self.questions, start=1):
            print(f"\nQuestion {number}:")
            user_answer = input(question.text + " ")

            if question.check_answer(user_answer):
                print("Correct! ✓")
                self.score += 1
            else:
                print(f"Wrong! Correct answer: {question.answer}")

        self.show_result()

    def show_result(self):
        total = len(self.questions)
        percentage = (self.score / total) * 100

        print("\n===================================")
        print("            QUIZ RESULT")
        print("===================================")
        print(f"Score: {self.score}/{total}")
        print(f"Percentage: {percentage:.2f}%")

        if percentage >= 80:
            print("Grade: A")
        elif percentage >= 70:
            print("Grade: B")
        elif percentage >= 60:
            print("Grade: C")
        elif percentage >= 50:
            print("Grade: D")
        else:
            print("Grade: F")


def main():
    questions = [
        Question(
            "What is the capital of Pakistan?",
            "Islamabad"
        ),
        Question(
            "Which language is used to create Python programs?",
            "Python"
        ),
        Question(
            "What keyword is used to create a class in Python?",
            "class"
        ),
        Question(
            "What function is used to display output in Python?",
            "print"
        )
    ]

    quiz = Quiz(questions)
    quiz.run()


if __name__ == "__main__":
    main()