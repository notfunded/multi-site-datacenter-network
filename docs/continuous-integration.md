# Continuous Integration

## Pipeline

GitHub Actions executes the network automation
regression suite on pushes, pull requests and
manual workflow dispatches.

## Validation stages

1. Checkout repository.
2. Configure Python 3.12.
3. Install pinned test dependencies.
4. Compile automation modules.
5. Validate the network inventory.
6. Generate FRRouting configurations.
7. Execute Pytest regression tests.
8. Upload JUnit test results.

## Local execution

    python3 -m venv .venv
    .venv/bin/pip install -r requirements-dev.txt
    .venv/bin/python -m pytest tests -v

## Test scope

Tests cover inventory dimensions, generated
configuration completeness, routing protocol
configuration, deterministic generation and
previously recorded operational evidence.

The hosted CI workflow does not deploy
the live Containerlab network.

Live protocol validation and failure injection
are performed separately in the Ubuntu lab.

## Local validation results

All 15 regression tests passed.

Hosted GitHub Actions execution is verified
separately through the repository Actions page.
