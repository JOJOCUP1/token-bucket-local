# token-bucket-local

## გახსნა Windows-ზე

GitHub-ზე აირჩიე **Code → Download ZIP**. არქივი მთლიანად ამოიღე საქაღალდეში და იქიდან გახსენი პროექტი.

ორჯერ დააწკაპუნე OPEN.cmd-ზე. საჭიროა Python 3.10 ან უფრო ახალი. პირველ გაშვებაზე pytest თავსდება პროექტის ვირტუალურ გარემოში.

**დამატებით**  
სასწავლო ამოცანაა. ტესტები აჩვენებს საწყის მდგომარეობას.

## შემოწმება

საწყისი ამოცანის 5 ტესტიდან 3 გავიდა. 2 ტესტი დავალებაში განზრახ დატოვებულ ხარვეზს აჩვენებს. მოჰყვება თავდაპირველი solution/golden_patch.diff ფაილი.

## სხვა ვერსიები

ძველი ვერსიების წყაროები ცალკე განშტოებებშია. მზა გამშვები მთავარ განშტოებაზეა.

- [token-bucket-rl-environment](https://github.com/JOJOCUP1/token-bucket-local/tree/version-167-token-bucket-rl-environment)

---

## თავდაპირველი ინსტრუქცია

# Token-Bucket Rate Limiter — Coding-Agent RL Environment

[![CI](https://github.com/JOJOCUP1/token-bucket-rl-environment/actions/workflows/ci.yml/badge.svg)](https://github.com/JOJOCUP1/token-bucket-rl-environment/actions/workflows/ci.yml)

A small, fully reproducible reinforcement-learning environment for evaluating an
AI agent's ability to fix a real software defect. It follows the same
`fail_to_pass` / `pass_to_pass` contract used by SWE-bench-style benchmarks: the
code ships broken, a hidden defect must be located and fixed, and a sparse binary
reward reports whether the fix is correct without regressing existing behaviour.

The subject under test is a token-bucket rate limiter with an injectable clock, so
the whole task is deterministic — no wall-clock `sleep`, no flaky timing.

## The task
`src/ratelimiter/token_bucket.py` refills more slowly than its configured rate
whenever it is polled frequently. The full bug report an agent receives is in
[`PROBLEM_STATEMENT.md`](PROBLEM_STATEMENT.md); the reference fix and a root-cause
write-up live in [`solution/`](solution/).

## Layout
    src/ratelimiter/token_bucket.py   implementation under test (ships broken)
    tests/test_token_bucket.py        fail_to_pass + pass_to_pass suite
    tests/fakeclock.py                deterministic injectable clock
    evaluate.py                       reward function -> JSON on stdout
    task.yaml                         machine-readable task + evaluation contract
    solution/golden_patch.diff        reference solution
    solution/NOTES.md                 root-cause analysis
    Dockerfile                        pinned, reproducible runtime

## Quickstart
    pip install -r requirements.txt

    # see the environment fail in its shipped state, then verify the golden fix
    make verify-broken
    make verify-golden

    # reward for the current implementation (1.0 = solved)
    python evaluate.py

Reproduce in a clean container:

    docker build -t token-bucket-rl . && docker run --rm token-bucket-rl

## Reward
`evaluate.py` returns `reward = 1.0` only when every `fail_to_pass` test passes
and every `pass_to_pass` test still passes; otherwise `0.0`. That is the signal
an RL loop optimises against.

## License
MIT

