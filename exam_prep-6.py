# === Stage 6: Связанная сущность ===
# Project: ExamPrep
class TrialExam:
    def __init__(self, title, topic_id, difficulty, date):
        self.title = title
        self.topic_id = topic_id
        self.difficulty = difficulty
        self.date = date
        self.score = None

    def add_score(self, score):
        self.score = score


class ExamPrep:
    def __init__(self):
        self._trial_exams = []
        self._trial_counter = 0

    def add_trial_exam(self, title, topic_id, difficulty, date):
        trial_exam = TrialExam(title, topic_id, difficulty, date)
        self._trial_counter += 1
        trial_exam.title = f"{self._trial_counter}. {trial_exam.title}"
        self._trial_exams.append(trial_exam)
        return trial_exam

    def get_trial_exam(self, trial_id):
        for trial_exam in self._trial_exams:
            if int(trial_exam.title.split(". ")[1]) == trial_id:
                return trial_exam
        return None

    def list_trial_exams(self):
        return self._trial_exams.copy()
