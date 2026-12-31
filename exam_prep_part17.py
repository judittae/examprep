# === Stage 17: Массовое обновление ===
# Project: ExamPrep
class ExamTopic:
    def __init__(self, name, subject, level, date):
        self.name = name
        self.subject = subject
        self.level = level
        self.date = date


def find_matching_topics(topics, subject=None, level=None, date=None):
    result = []
    for topic in topics:
        if subject is not None and topic.subject != subject:
            continue
        if level is not None and topic.level != level:
            continue
        if date is not None and topic.date != date:
            continue
        result.append(topic)
    return result


def preview_changes(topics, subject=None, level=None, date=None, new_level=None):
    matching = find_matching_topics(topics, subject, level, date)
    preview = []
    for topic in matching:
        preview.append(
            "Название: {name}, Предмет: {subject}, "
            "Уровень: {old_level}->{new_level}, Дата: {date}".format(
                name=topic.name,
                subject=topic.subject,
                old_level=topic.level,
                new_level=new_level,
                date=topic.date,
            )
        )
    return preview


def apply_changes(topics, subject=None, level=None, date=None, new_level=None):
    matching = find_matching_topics(topics, subject, level, date)
    for topic in matching:
        topic.level = new_level
    return matching


if __name__ == "__main__":
    sample_topics = [
        ExamTopic("Алгебра 1", "Математика", "Базовый", "2025-01-15"),
        ExamTopic("Геометрия", "Математика", "Базовый", "2025-01-20"),
        ExamTopic("История", "Обществознание", "Профильный", "2025-02-01"),
        ExamTopic("Физика", "Физика", "Базовый", "2025-01-15"),
    ]

    print("Предпросмотр изменений:")
    for change in preview_changes(sample_topics, subject="Математика", new_level="Профильный"):
        print(change)

    apply_changes(sample_topics, subject="Математика", new_level="Профильный")

    print("\nОбновлённые темы:")
    for topic in sample_topics:
        print(topic.name, topic.subject, topic.level, topic.date)
