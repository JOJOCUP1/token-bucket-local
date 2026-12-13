# Rate limiter refills too slowly under frequent polling

## Summary
`TokenBucket` (in `src/ratelimiter/token_bucket.py`) is meant to refill at a
steady `rate` tokens per second. In production it hands out tokens noticeably
slower than configured whenever callers poll it often.

## Steps to reproduce
Configure a limiter at 1 token/second starting empty, then check it roughly
every 0.25 seconds:

    bucket = TokenBucket(rate=1.0, capacity=100, initial_tokens=0)
    # poll every ~0.25s for 4 seconds

## Expected
After 4 seconds about 4 requests should be permitted (one per second).

## Actual
Zero requests are permitted. As long as each interval between calls is shorter
than the time needed to earn one whole token, the bucket never refills at all,
and polling more frequently makes it worse.

## Task
Fix `TokenBucket` so the effective refill rate matches the configured `rate`
regardless of how frequently it is polled. Keep the public API unchanged
(`allow`, the `tokens` property, and the constructor signature), and make sure
the bucket still never holds more than `capacity` tokens.
