# Mars Rover

A command-line implementation of the Mars Rover kata, built step by step with
AI agents for architecture, requirements, CI/CD and test-driven development.

**Documentation:** https://mmmmsc.github.io/agentic-sdlc-mirjana-scekic/

## What the kata solves

A rover lands on a rectangular grid on Mars. The operator gives it a starting
position, an orientation (`N`, `E`, `S`, `W`) and a string of commands:

| Command | Meaning |
|---------|---------|
| `F` | Move one cell forward |
| `B` | Move one cell backward |
| `L` | Rotate 90° left |
| `R` | Rotate 90° right |

The grid wraps at its edges, so a rover leaving the top edge appears at the
bottom. If the next cell holds an obstacle, the rover stops before it, keeps
its last valid position and reports the obstacle. Invalid input (an unknown
command, a start position outside the grid, a bad orientation) is rejected
with an error message.

## Tech stack and architecture

- Python 3.12, standard library only at runtime
- pytest for tests, run inside a Docker container
- GitHub Actions for CI (tests) and documentation deployment (Sphinx → GitHub Pages)
- pre-commit hooks: black, isort, ruff, bandit, detect-secrets and a Docker test run

The application is a single process with four components
([building block view](https://mmmmsc.github.io/agentic-sdlc-mirjana-scekic/architecture/05-building-block-view.html)):

```text
CLI  →  Command Processor  →  Rover Controller  →  Mars Grid
```

| Component | Responsibility |
|-----------|----------------|
| CLI (`cli.py`) | Reads arguments, prints the result to stdout and errors to stderr |
| Command Processor (`command_processor.py`) | Parses and validates input, sets up the run |
| Rover Controller (`rover_controller.py`) | Applies movement and rotation, halts on obstacles |
| Mars Grid (`mars_grid.py`) | Grid size, boundary wrapping, obstacle lookup |

## Build and run locally

You need Docker.

```bash
docker build -t mars-rover .
docker run --rm mars-rover python -m mars_rover \
  --grid 5 5 --position 0 0 --direction N --commands FFRFF
```

Output:

```text
Position: (2, 2)
Direction: E
Obstacle: None
```

With obstacles (pairs of `x y` coordinates):

```bash
docker run --rm mars-rover python -m mars_rover \
  --grid 5 5 --position 0 0 --direction N --commands FFF --obstacles 0 2
```

The rover stops at `(0, 1)` and reports the obstacle at `(0, 2)`.

## Run the tests

The image runs the test suite by default:

```bash
docker build -t mars-rover .
docker run --rm mars-rover
```

Every test name starts with the Story/Scenario ID it verifies, for example
`test_rover_be_002_1_s1_given_rover_facing_north_when_r_then_faces_east`, and
each test is written as GIVEN / WHEN / THEN steps.

## Build the documentation

```bash
pip install -r docs/requirements.txt
cp README.md docs/README.md
cd docs && make html
```

The site is written to `docs/_build/html/`. On every push to `main` that
changes `README.md` or `docs/**`, GitHub Actions publishes it to GitHub Pages.

## Project structure

```text
.
├── src/mars_rover/          # Application code
├── tests/                   # pytest suite, one test per scenario
├── docs/
│   ├── architecture/        # arc42 chapters and C4/PlantUML diagrams
│   ├── user-stories/        # Story inventory and story bundles
│   ├── conf.py, index.rst   # Sphinx configuration
│   └── requirements.txt     # Sphinx dependencies
├── .kiro/agents/            # AI agents (git, architecture, requirements, CI/CD, TDD/BDD)
├── .github/workflows/       # CI and documentation pipelines
├── scripts/hooks/           # pre-commit hook scripts
├── Dockerfile
└── requirements.txt         # Test dependencies
```

## Course progress

This project is part of the course *Agentic SDLC: Building a Software Factory*.

- [x] Module 1: Git — workflow agent
- [x] Module 2: Software Architecture — arc42 design agent
- [x] Module 3: Software Requirements — user story derivation agent
- [x] Module 4: CI/CD — deployment pipeline agent
- [x] Module 5: TDD/BDD — multi-agent test system
- [ ] Module 6: Final Project — individual kata using all agents

## Author

Mirjana Šćekić — [@mmmmsc](https://github.com/mmmmsc)

## License

[MIT](https://github.com/mmmmsc/agentic-sdlc-mirjana-scekic/blob/main/LICENSE)
