# === Stage 9: Фильтрация записей ===
# Project: ExamPrep
def filter_topics_by_subject_and_date_range(
    topics,
    subject=None,
    start_date=None,
    end_date=None,
):
    """Фильтрация тем по предмету и диапазону дат.

    subject — точное совпадение названия предмета.
    start_date / end_date — строки в формате «ГГГГ-ММ-ДД»;
    границы включены.
    """
    result = []
    for topic in topics:
        if subject is not None and topic.get("предмет") != subject:
            continue
        topic_date = topic.get("дата")
        if topic_date is None:
            continue
        if start_date is not None and topic_date < start_date:
            continue
        if end_date is not None and topic_date > end_date:
            continue
        result.append(topic)
    return result


def parse_date(value):
    """Преобразование значения даты в объект date.

    Принимает строку «ГГГГ-ММ-ДД». Возвращает либо datetime.date,
    либо None, если parsing не удался.
    """
    if value is None:
        return None
    try:
        return datetime.date.fromisoformat(value)
    except (ValueError, TypeError):
        return None


def filter_topics(
    topics,
    subject=None,
    start_date=None,
    end_date=None,
):
    """Универсальная фильтрация тем.

    subject — точное совпадение предмета.
    start_date / end_date — диапазоны в «ГГГГ-ММ-ДД» (включительно).
    """
    parsed_start = parse_date(start_date)
    parsed_end = parse_date(end_date)

    result = []
    for topic in topics:
        if subject is not None and topic.get("предмет") != subject:
            continue
        topic_date = parse_date(topic.get("дата"))
        if topic_date is None:
            continue
        if parsed_start is not None and topic_date < parsed_start:
            continue
        if parsed_end is not None and topic_date > parsed_end:
            continue
        result.append(topic)
    return result
