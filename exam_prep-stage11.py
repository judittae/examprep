# === Stage 11: Текстовый поиск ===
# Project: ExamPrep
import re


def highlight_matches(text: str, needle: str) -> str:
    if not needle:
        return text
    pattern = re.compile(re.escape(needle), re.IGNORECASE)
    return pattern.sub(lambda _m: f"\033[1;33m{_m.group()}\033[0m", text)


def search_topics(topics, needle: str):
    needle = needle.strip()
    if not needle:
        return []
    pattern = re.compile(re.escape(needle), re.IGNORECASE)
    results = []
    for topic in topics:
        for field in ("название", "предмет", "уровень", "дата"):
            value = getattr(topic, field, "")
            if pattern.search(value):
                results.append(topic)
                break
    return results


def format_topic(topic) -> str:
    return (
        f"[{topic.уровень}] {topic.название} "
        f"({topic.предмет}) — {topic.дата}"
    )


def search_menu():
    print("Поиск по темам")
    query = input("Текст для поиска: ").strip()
    if not query:
        print("Поиск отменён")
        return
    print(f"Совпадения по «{query}»:")
    for topic in search_topics(topics, query):
        print("  " + highlight_matches(format_topic(topic), query))
    print()
