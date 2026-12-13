import pytest

from ratelimiter.token_bucket import TokenBucket
from fakeclock import FakeClock


@pytest.mark.fail_to_pass
def test_refills_at_configured_rate_under_frequent_polling():
    # 1 token/sec, starting empty. Poll every 0.25s for 4 seconds. Exactly four
    # tokens should be earned and consumed (one per second). 0.25 is exact in
    # binary, so the boundaries are not subject to floating-point drift.
    clock = FakeClock()
    bucket = TokenBucket(rate=1.0, capacity=100, initial_tokens=0, now=clock)

    allowed = 0
    for _ in range(16):  # 16 * 0.25s == 4.0s
        clock.advance(0.25)
        if bucket.allow():
            allowed += 1

    assert allowed == 4


@pytest.mark.fail_to_pass
def test_sub_token_time_is_not_discarded():
    # Two 0.6s steps (1.2s total) of a 1/sec limiter starting empty. At least one
    # request must be permitted; discarding the fractional remainder starves it.
    clock = FakeClock()
    bucket = TokenBucket(rate=1.0, capacity=10, initial_tokens=0, now=clock)

    clock.advance(0.6)
    first = bucket.allow()
    clock.advance(0.6)
    second = bucket.allow()

    assert (first or second) is True


@pytest.mark.pass_to_pass
def test_full_bucket_allows_immediate_burst():
    clock = FakeClock()
    bucket = TokenBucket(rate=1.0, capacity=5, now=clock)  # starts full
    assert sum(bucket.allow() for _ in range(5)) == 5
    assert bucket.allow() is False


@pytest.mark.pass_to_pass
def test_never_exceeds_capacity_when_idle():
    clock = FakeClock()
    bucket = TokenBucket(rate=2.0, capacity=5, now=clock)  # starts full
    clock.advance(100.0)
    assert bucket.tokens == 5


@pytest.mark.pass_to_pass
def test_rejects_invalid_configuration():
    with pytest.raises(ValueError):
        TokenBucket(rate=0, capacity=5)
    with pytest.raises(ValueError):
        TokenBucket(rate=1, capacity=0)

    bucket = TokenBucket(rate=1, capacity=5)
    with pytest.raises(ValueError):
        bucket.allow(cost=0)
