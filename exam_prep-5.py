# === Stage 5: Удаление и восстановление ===
# Project: ExamPrep
from datetime import datetime


class SoftDeletedTopic:
    """Тема, помеченная как мягко удалённая, с возможностью восстановления."""

    def __init__(self, name, subject, level, date, deleted=False):
        self.id = None
        self.name = name
        self.subject = subject
        self.level = level
        self.date = date
        self.deleted = deleted
        self.deleted_at = None

    def delete(self):
        self.deleted = True
        self.deleted_at = datetime.now()
        return self

    def restore(self):
        self.deleted = False
        self.deleted_at = None
        return self


class TopicRepository:
    """Хранит темы и поддерживает удаление с восстановлением."""

    def __init__(self):
        self._store = {}

    def add(self, topic):
        self._store[topic.id] = topic
        return topic

    def get(self, topic_id):
        return self._store.get(topic_id)

    def remove(self, topic_id):
        topic = self._store.get(topic_id)
        if topic is not None:
            topic.delete()
            return topic
        return None

    def restore(self, topic_id):
        topic = self._store.get(topic_id)
        if topic is not None:
            topic.restore()
            return topic
        return None

    def get_active(self):
        return [t for t in self._store.values() if not t.deleted]

    def get_all(self):
        return list(self._store.values())

    def count_deleted(self):
        return sum(1 for t in self._store.values() if t.deleted)


if __name__ == "__main__":
    repo = TopicRepository()

    topic = SoftDeletedTopic("Алгебра", "Математика", "Средний", "2024-05-01")
    topic.id = 1
    repo.add(topic)

    repo.remove(1)
    print("Удалена:", repo.get(1).deleted)

    repo.restore(1)
    print("Восстановлена:", repo.get(1).deleted)

    print("Активных тем:", len(repo.get_active()))
    print("Всего тем:", len(repo.get_all()))
    print("Удалённых тем:", repo.count_deleted())
