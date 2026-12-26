# === Stage 15: Поиск дубликатов ===
# Project: ExamPrep
def normalize_value(value):
    if value is None:
        return ''
    return str(value).strip().lower()


def normalize_name(name):
    tokens = name.split()
    tokens = [token for token in tokens if token != '']
    return ' '.join(tokens)


def normalize_subject(subject):
    tokens = subject.split()
    tokens = [token for token in tokens if token != '']
    return ' '.join(token for token in reversed(tokens))


def normalize_level(level):
    return normalize_value(level).strip()


def normalize_date(date):
    if date is None:
        return ''
    return normalize_value(date).replace('.', '').replace('-', '').replace('/', '').strip()


def normalize_topic(topic):
    return (
        normalize_name(topic['name'])
        + '|'
        + normalize_subject(topic['subject'])
        + '|'
        + normalize_level(topic['level'])
        + '|'
        + normalize_date(topic['date'])
    )


def find_duplicate_topics(topics):
    normalized = [normalize_topic(topic) for topic in topics]
    seen = {}
    duplicates = []
    for index, value in enumerate(normalized):
        if value in seen and index not in seen[value]:
            duplicates.append(index)
        if index not in seen[value]:
            seen[value] = [index]
        else:
            seen[value].append(index)
    return duplicates
