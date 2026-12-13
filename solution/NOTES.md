# Reference solution notes

## Root cause
`_refill` advanced `self._last_refill` to `now` on every call, but only credited
whole tokens (`int(elapsed * rate)`). The fractional remainder of the elapsed
time — the part that had not yet accumulated into a full token — was discarded
each time the method ran. When callers polled more often than once per
token-interval, every interval rounded down to zero credited tokens while still
resetting the clock, so accumulated time never carried forward and the bucket
never advanced.

## Fix
Advance `last_refill` only by the time actually represented by the tokens that
were credited (`added / rate`), carrying the sub-token remainder forward to the
next call. When the bucket reaches `capacity` there is nowhere to bank surplus
time, so in that case the timestamp is snapped to `now` to avoid accumulating
unbounded credit while the bucket sits full.

## Verification
The `fail_to_pass` tests reproduce the starvation and pass after the fix; the
`pass_to_pass` tests confirm the burst behaviour, capacity ceiling, and input
validation are unchanged.
