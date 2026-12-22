# === Stage 25: Скользящее среднее ===
# Project: SkinCareLog
from collections import deque


class MovingAverage:
    """Sliding window average over a numeric signal."""

    def __init__(self, window):
        self.window = max(1, int(window))
        self._buffer = deque(maxlen=self.window)
        self._sum = 0.0

    def add(self, value):
        self._buffer.append(value)
        self._sum += value
        return self.mean

    @property
    def mean(self):
        if not self._buffer:
            return None
        return self._sum / len(self._buffer)

    def clear(self):
        self._buffer.clear()
        self._sum = 0.0
