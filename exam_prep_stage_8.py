# === Stage 8: Генерация идентификаторов ===
# Project: ExamPrep
import string
import secrets


PROJECT_PREFIX = "exam"


def generate_unique_id(prefix, existing_ids, length=8):
    """Генерация уникального идентификатора с префиксом проекта и проверкой коллизий.

    Формат: {prefix}-{6 символов из алфавита}-{случайные символы}.
    Алфавит: строчные буквы, цифры и символ подчёркивания.
    Проверяет коллизии с уже существующими идентификаторами.
    """
    alphabet = string.ascii_lowercase + string.digits + "_"
    max_attempts = 1000

    for _ in range(max_attempts):
        random_part = "".join(secrets.choice(alphabet) for _ in range(length))
        candidate = f"{prefix}-{random_part}"

        if candidate not in existing_ids:
            return candidate

    raise ValueError(
        f"Не удалось сгенерировать уникальный идентификатор "
        f"для проекта '{prefix}' после {max_attempts} попыток. "
        f"Слишком много существующих идентификаторов."
    )


def make_id_set(existing_ids):
    """Помогает отслеживать уже использованные идентификаторы."""
    return set(existing_ids)


def add_id_to_set(id_set, new_id):
    """Добавляет идентификатор в множество, если он ещё не там есть."""
    if new_id not in id_set:
        id_set.add(new_id)
    return id_set


if __name__ == "__main__":
    sample_ids = ["exam-abc123", "exam-def456"]
    new_id = generate_unique_id("exam", sample_ids)
    print(new_id)
    print(len(new_id.split("-")), "частей в идентификаторе")
    print(new_id not in sample_ids, "уникален")
