from question_model import Question
class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Question: {self.question_number}: {current_question.text} (True/False) -")
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, current_answer):
        if user_answer.lower() == current_answer.lower():
            print(f"Correct! {user_answer}")
            self.score += 1
        else:
            print(f"Incorrect. {user_answer}")
        print(current_answer)
        print(self.score)




