# HyperExecute Python Behave + Playwright Sample

BDD test suite using [Behave](https://behave.readthedocs.io/) and [Playwright](https://playwright.dev/python/) for the Salesgenie registration flow, designed to run on [LambdaTest HyperExecute](https://hyperexecute.lambdatest.com/).

---

## Prerequisites

- Python 3.10+
- Node.js (for Playwright browser binaries)
- [Poetry](https://python-poetry.org/docs/#installation)
- A [LambdaTest](https://www.lambdatest.com/) account (for cloud execution)

---

## Project Structure

```
python/
├── features/
│   ├── environment.py              # Behave hooks — sets up LambdaTest browser
│   ├── salesgenie_registration.feature
│   └── steps/
│       └── salesgenie_steps.py
├── hyperexecute.yaml               # HyperExecute config for cloud execution
├── pavement.py                     # Paver tasks (install / test)
├── pyproject.toml                  # Poetry dependencies
└── salesgenie_local.py             # Local test runner script
```

---

## Run Locally

### 1. Install dependencies

```bash
pip install poetry
poetry install
poetry run playwright install chromium
```

### 2. Set your LambdaTest credentials

```bash
export LT_USERNAME="your_lt_username"
export LT_ACCESS_KEY="your_lt_access_key"
```

> Find your credentials at [LambdaTest Automation Dashboard](https://accounts.lambdatest.com/detail/profile).

### 3. Run the tests

```bash
poetry run behave features/
```

Or using Paver:

```bash
poetry run paver test
```

---

## Run on HyperExecute

### 1. Download the HyperExecute CLI

**macOS:**
```bash
curl -O https://downloads.lambdatest.com/hyperexecute/darwin/hyperexecute
chmod +x hyperexecute
```

**Windows:**
```bash
curl -O https://downloads.lambdatest.com/hyperexecute/windows/hyperexecute.exe
```

**Linux:**
```bash
curl -O https://downloads.lambdatest.com/hyperexecute/linux/hyperexecute
chmod +x hyperexecute
```

### 2. Set your LambdaTest credentials

```bash
export LT_USERNAME="your_lt_username"
export LT_ACCESS_KEY="your_lt_access_key"
```

### 3. Trigger the job

```bash
./hyperexecute --user $LT_USERNAME --key $LT_ACCESS_KEY --config hyperexecute.yaml
```

HyperExecute will auto-discover all `.feature` files and run them in parallel across VMs.

### 4. View results

Go to [HyperExecute Dashboard](https://hyperexecute.lambdatest.com/) to see live logs, video recordings, and test reports.

---

## Key HyperExecute Config (`hyperexecute.yaml`)

| Field | Value | Description |
|---|---|---|
| `runson` | `mac` | Runs on macOS VMs |
| `autosplit` | `true` | Auto-distributes tests across VMs |
| `concurrency` | `2` | 2 parallel VMs |
| `runtime` | Python 3.11 | Runtime environment |
| `tunnel` | `true` | Enables LambdaTest tunnel for local URLs |

---

## Resources

- [HyperExecute Docs](https://www.lambdatest.com/support/docs/getting-started-with-hyperexecute/)
- [Behave Docs](https://behave.readthedocs.io/)
- [Playwright Python Docs](https://playwright.dev/python/docs/intro)
- [LambdaTest Playwright Docs](https://www.lambdatest.com/support/docs/playwright-testing/)
