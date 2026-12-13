.PHONY: install test eval verify-broken verify-golden clean

install:
	pip install -r requirements.txt

test:
	pytest

eval:
	python evaluate.py

verify-broken:
	if pytest -m fail_to_pass -q; then echo "ERROR: fail_to_pass passed on shipped code"; exit 1; else echo "OK: environment starts broken"; fi
	pytest -m pass_to_pass -q

verify-golden:
	git apply solution/golden_patch.diff
	pytest -q; status=$$?; git checkout -- src/ratelimiter/token_bucket.py; exit $$status

clean:
	rm -rf .pytest_cache
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
