import random
import pandas as pd
import json


class ExcelToJsonParser:
    def __init__(self):
        self.questions = []
        self.choices = []
        self.answers = []

    def parse(self, file_path):
        # Read the Excel file into a DataFrame
        df = pd.read_excel(file_path, header=None)

        current_question = None
        current_choices = []

        for index, row in df.iterrows():
            if row[1] == "Q":
                if current_question is not None:
                    self.choices.append(current_choices)
                    current_choices = []

                current_question = row[0].strip()
                self.questions.append(current_question)

            elif row[1] == 1:
                correct_answer = row[0].strip()
                current_choices.append(correct_answer)
                self.answers.append(correct_answer)

            else:
                choice = row[0].strip()
                current_choices.append(choice)

        if current_choices:
            self.choices.append(current_choices)

        return {
            "questions": self.questions,
            "choices": self.choices,
            "answers": self.answers,
        }


class RandomQuestionSelector:

    def select_random_questions(self, parsed_data, num_questions):
        questions = parsed_data["questions"]
        choices = parsed_data["choices"]
        answers = parsed_data["answers"]
        if num_questions > len(questions):
            num_questions = len(questions)

        selected_indices = random.sample(range(len(questions)), num_questions)
        selected_questions = []
        selected_choices = []
        selected_answers = []

        for index in selected_indices:
            selected_questions.append(questions[index])
            selected_choices.append(choices[index])
            selected_answers.append(answers[index])

        return {
            "questions": selected_questions,
            "choices": selected_choices,
            "answers": selected_answers,
        }


class ChoiceRandomizer:

    def randomize_choices(self, parsed_data):
        questions = parsed_data["questions"]
        choices = parsed_data["choices"]
        answers = parsed_data["answers"]
        randomized_choices = []

        for i in range(len(questions)):
            current_choices = choices[i][:]
            random.shuffle(current_choices)
            randomized_choices.append(current_choices)
        return {
            "questions": questions,
            "choices": randomized_choices,
            "answers": answers,
        }


class MCQFacade:
    def __init__(self):
        self.parser = ExcelToJsonParser()
        self.questionsNumber = RandomQuestionSelector()
        self.randomize = ChoiceRandomizer()

    def process_file(self, file_content, num_questions, israndom=True):
        content = self.parser.parse(file_content)
        filtered_questions = self.questionsNumber.select_random_questions(
            content, num_questions
        )
        if israndom:
            filtered_questions = self.randomize.randomize_choices(filtered_questions)
        return json.dumps(filtered_questions, indent=4)
