# Q187-HubWorks 🐳

![cover](assets/cover.png)

![Python](https://img.shields.io/badge/python-3.12-blue) ![Offline](https://img.shields.io/badge/offline-deterministic-purple) ![Fleet](https://img.shields.io/badge/Q187-fleet%20ops-blue) ![License](https://img.shields.io/badge/license-MIT-green)
![Role](https://img.shields.io/badge/role-hub-ops-orange)

## What is this about? 📖

Q187-HubWorks generates and guards Docker Hub packs for any family engine from its recorded data: short descriptions of exactly 100 characters, the family's three categories, and overviews held under Hub's 25,000-character limit by a hard guard that refuses oversized text — the lesson of 2026-12-04, when a 336,926-char overview bounced.

## What this does? ⚙️

- `pack <engine>` writes short-description.txt (exactly 100 chars), categories.txt, and overview.md into ./hubpack/<engine>/
- `verify <engine>` measures an existing pack in ~/workspace/your_files/ against both limits
- `limits` prints the three hard limits

## How does this works? 🪜

1. **Load the engine's recorded totals and receipt**
2. **Build the short with the family template and clause-fill it to exactly 100 chars**
3. **Render the compact overview and pass it through the 25,000-char guard (raise if over)**
4. **Write the pack files**

## Requirements? 🧰

- Python 3.12 (pure standard library)
- No network access needed — fully offline and deterministic 🔒
- The Q187 family workspace on disk (engine dirs under `~/workspace/`)

## Who is this for? 🎯

- Darion Kellar — owner and operator of the Q187 fleet 👑
- Anyone maintaining, scaling, testing, or deploying the 51 Q187 engines + Repo-DivisionX
- Reviewers who want receipt-backed, reproducible fleet state

## Who is this against? 🚫

- Ad-hoc spreadsheets and hand-kept fleet lists that drift from the engines
- Tools that invent values — every number here traces to a report, a receipt, or a live local run
- Anything that needs a cloud account, a token, or a network call to answer a fleet question

## Where to install this? 📍

- In the Q187 workspace, next to the engines it serves: `~/workspace/q187-hubworks/`
- Any machine with Python 3.12 — laptop, VM, or container 🐳

## How to install this? 🛠️

```bash
cd ~/workspace/q187-hubworks
python main.py checks        # self-verification, prints CHECKS n/n
python main.py pack Q187x51   # first working mode
docker build -t credkellar/q187-hubworks .   # optional container
docker run --rm credkellar/q187-hubworks
```

## Modes 🕹️

| Command | What it does |
|---|---|
| `python main.py checks` | 100-char + guard self-verification over all 52 engines |
| `python main.py pack Q187x51` | generate a pack into ./hubpack/ |
| `python main.py verify Q187x43` | measure an existing pack |
| `python main.py limits` | the hard limits |

## Flowcharts per script 🗺️

### `main.py`

```mermaid
flowchart TD
    A["▶️ Start: python main.py"] --> B["Parse mode + args"]
    B --> C["Load seeded fleet data"]
    C --> D["Run the requested mode"]
    D --> E["Print deterministic output"]
    E --> F["✅ Exit 0"]
```

### `make_cover.py`

```mermaid
flowchart TD
    A["▶️ Start"] --> B["Open 2736×912 canvas"]
    B --> C["Draw panels + grid"]
    C --> D["Render title: Q187-HubWorks"]
    D --> E["💾 Save assets/cover.png"]
```

### `conftest.py`

```mermaid
flowchart TD
    A["🧪 pytest starts"] --> B["conftest puts repo root on sys.path"]
    B --> C["tests import main"]
    C --> D["✅ Fixtures ready"]
```

### `tests/test_main.py`

```mermaid
flowchart TD
    A["🧪 Collect tests"] --> B["Run checks-mode test"]
    B --> C["Run per-mode tests"]
    C --> D["Assert counts + receipts"]
    D --> E["✅ All passed"]
```

### `Dockerfile`

```mermaid
flowchart TD
    A["🐳 docker build"] --> B["FROM python:3.12-slim"]
    B --> C["COPY the proven file set"]
    C --> D["CMD python main.py checks"]
    D --> E["✅ Container self-verifies"]
```

## Full project structure 🌳

```text
q187-hubworks/
├── ABOUT.txt            # 📄 exactly-350-char description
├── Dockerfile           # 🐳 container, COPY set proven by checks
├── README.md            # 📖 this file
├── assets/
│   └── cover.png        # 🖼️ 2736×912 cover
├── conftest.py          # 🧪 pytest path setup
├── main.py              # 🐍 the tool (stdlib only)
├── make_cover.py        # 🎨 cover factory (Pillow)
├── requirements.txt     # 📦 dependency note
└── tests/
    └── test_main.py     # 🧪 pytest suite
```

## Verified ✅

- `python main.py checks` — see the live CHECKS line when run; the build report records it
- pytest suite in `tests/` — run with the family venv
- Dockerfile COPY set proven: checks pass in a temp dir holding exactly those files

*Part of Darion Kellar's Q187 fleet-ops deck — 10 tools for 52 engines. 🛰️*
