# === Stage 16: Слияние записей ===
# Project: ExamPrep
def merge_records(records, fields):
    """
    Объединяет две записи по списку полей, выбирая победителя для каждого поля.

    records: список (или итерируемый) записей, каждая — словарь или объект с атрибутами.
    fields:  список полей, для которых нужно выбрать победителя между двумя записями.

    Победитель определяется по возрастанию значения (min). Если значения не
    сопоставимы между собой (например, разные типы), победителем становится
    None для соответствующего поля. Результат — список из двух новых записей,
    содержащих по одному значению каждого объединяемого поля.
    """
    def normalize(record):
        if hasattr(record, '__dict__'):
            return {key: getattr(record, key) for key in fields if hasattr(record, key)}
        return {key: record.get(key) for key in fields}

    def comparable(a, b):
        return isinstance(a, type(b)) and a is not None and b is not None

    def pick(a, b):
        if a is None and b is None:
            return None
        if a is None:
            return b
        if b is None:
            return a
        if comparable(a, b):
            return a if a <= b else b
        return None

    merged = []
    for i in range(len(records)):
        base = normalize(records[i])
        for j in range(i + 1, len(records)):
            other = normalize(records[j])
            result = {}
            for field in fields:
                result[field] = pick(base.get(field), other.get(field))
            merged.append(result)
    return merged


if __name__ == '__main__':
    sample = [
        {'name': 'Алгебра', 'subject': 'Математика', 'level': 'Средний', 'date': '2025-06-01'},
        {'name': 'Геометрия', 'subject': 'Математика', 'level': 'Высокий', 'date': '2025-05-20'},
    ]
    for record in merge_records(sample, ['name', 'subject', 'level', 'date']):
        print(record)
