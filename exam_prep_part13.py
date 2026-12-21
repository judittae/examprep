# === Stage 13: Группировка ===
# Project: ExamPrep
import collections


def group_by_subject(temas):
    groups = collections.defaultdict(list)
    counts = collections.Counter()

    for tema in temas:
        subject = tema["предмет"]
        groups[subject].append(tema)
        counts[subject] += 1

    result = {}
    for subject, count in counts.items():
        result[subject] = {
            "предмет": subject,
            "количество": count,
            "темы": groups[subject],
        }

    return result


def summarize(subject_groups):
    total = sum(group["количество"] for group in subject_groups.values())

    lines = []
    for group in subject_groups.values():
        lines.append(
            f"Предмет: {group['предмет']} | Тем: {group['количество']}"
        )

    lines.append(f"Всего тем: {total}")

    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"название": "Уравнения", "предмет": "Математика", "уровень": "Средний", "дата": "2025-01-10"},
        {"название": "Фразы", "предмет": "Русский язык", "уровень": "Базовый", "дата": "2025-01-12"},
        {"название": "Формулы", "предмет": "Математика", "уровень": "Высокий", "дата": "2025-01-15"},
        {"название": "Грамматика", "предмет": "Русский язык", "уровень": "Средний", "дата": "2025-01-18"},
    ]

    grouped = group_by_subject(sample)
    print(summarize(grouped))
