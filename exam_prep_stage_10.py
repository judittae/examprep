# === Stage 10: Сортировка записей ===
# Project: ExamPrep
def sort_topics_by_name(topics, reverse=False):
    """Сортирует список тем по названию, по возрастанию или убыванию."""
    return sorted(topics, key=lambda topic: topic.get("name", ""), reverse=reverse)


def sort_topics_by_date(topics, reverse=False):
    """Сортирует список тем по дате создания, по возрастанию или убыванию."""
    return sorted(topics, key=lambda topic: topic.get("date", ""), reverse=reverse)
