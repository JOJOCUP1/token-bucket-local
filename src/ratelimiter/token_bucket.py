"""Token-bucket rate limiter with an injectable monotonic clock."""

from __future__ import annotations

import time
from typing import Callable, Optional


class TokenBucket:
    def __init__(
        self,
        rate: float,
        capacity: int,
        *,
        initial_tokens: Optional[int] = None,
        now: Optional[Callable[[], float]] = None,
    ) -> None:
        if rate <= 0:
            raise ValueError("rate must be positive")
        if capacity <= 0:
            raise ValueError("capacity must be positive")

        self._rate = float(rate)
        self._capacity = int(capacity)
        self._now = now if now is not None else time.monotonic

        start = capacity if initial_tokens is None else int(initial_tokens)
        if start < 0:
            raise ValueError("initial_tokens must be non-negative")
        self._tokens = min(self._capacity, start)
        self._last_refill = self._now()

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def rate(self) -> float:
        return self._rate

    @property
    def tokens(self) -> int:
        self._refill(self._now())
        return self._tokens

    def _refill(self, now: float) -> None:
        elapsed = now - self._last_refill
        if elapsed <= 0:
            return

        self._last_refill = now
        added = int(elapsed * self._rate)
        if added > 0:
            self._tokens = min(self._capacity, self._tokens + added)

    def allow(self, cost: int = 1) -> bool:
        if cost <= 0:
            raise ValueError("cost must be positive")
        self._refill(self._now())
        if self._tokens >= cost:
            self._tokens -= cost
            return True
        return False
