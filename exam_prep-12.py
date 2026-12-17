# === Stage 12: Поиск по нескольким словам ===
# Project: ExamPrep
from typing import List, Dict, Set, Tuple


class TopicSearch:
    def __init__(self, topics: Dict[str, Dict]):
        self._topics = topics

    def search(self, query: str) -> List[Dict]:
        tokens = self._parse(query)
        if not tokens:
            return []
        matches: List[Dict] = []
        for topic in self._topics.values():
            if self._matches(topic, tokens):
                matches.append(topic)
        return matches

    def _parse(self, query: str) -> Tuple[List[str], Set[str]]:
        included: List[str] = []
        excluded: Set[str] = set()
        for token in query.split():
            if token.startswith("-"):
                excluded.add(token[1:].strip().lower())
            else:
                included.append(token.strip().lower())
        return included, excluded

    def _matches(self, topic: Dict, tokens: Tuple[List[str], Set[str]]) -> bool:
        text = self._build_text(topic)
        included, excluded = tokens
        if not included:
            return not excluded.intersection(text.split())
        words = set(text.split())
        for word in included:
            if word not in words:
                return False
        return not excluded.intersection(words)

    def _build_text(self, topic: Dict) -> str:
        return " ".join(
            str(value).lower() for value in topic.values() if value
        )
