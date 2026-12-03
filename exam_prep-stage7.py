# === Stage 7: Связи между сущностями ===
# Project: ExamPrep
def get_trials_for_topic(trials, topic_id):
    return [trial for trial in trials if trial["topic_id"] == topic_id]


def validate_topic_trials_link(trials, topics):
    topic_ids = set(topic["id"] for topic in topics)
    for trial in trials:
        if trial["topic_id"] not in topic_ids:
            print(f"Связь нарушена: пробная работа {trial['id']} ссылается на несуществующую тему {trial['topic_id']}")


if __name__ == "__main__":
    topics = [
        {"id": 1, "name": "Алгебра", "subject": "Математика", "level": "Средний", "date": "2025-01-10"},
        {"id": 2, "name": "Геометрия", "subject": "Математика", "level": "Высокий", "date": "2025-01-15"},
        {"id": 3, "name": "Химия", "subject": "Химия", "level": "Средний", "date": "2025-02-01"},
    ]

    trials = [
        {"id": 10, "topic_id": 1, "score": 85, "deadline": "2025-03-01"},
        {"id": 11, "topic_id": 1, "score": 90, "deadline": "2025-03-05"},
        {"id": 12, "topic_id": 2, "score": 75, "deadline": "2025-03-10"},
        {"id": 13, "topic_id": 3, "score": 80, "deadline": "2025-03-15"},
        {"id": 14, "topic_id": 99, "score": 70, "deadline": "2025-03-20"},
    ]

    print("Пробные работы для темы 'Алгебра':")
    topic_trials = get_trials_for_topic(trials, 1)
    for t in topic_trials:
        print(f"  Тема: {t['topic_id']}, Оценка: {t['score']}, Срок: {t['deadline']}")

    print("\nПроверка целостности связей:")
    validate_topic_trials_link(trials, topics)
    print("Проверка завершена.")
