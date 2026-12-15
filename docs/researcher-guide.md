# Researcher quick start

TERRAIN is an inert abstract grid simulation, suitable for studying reproducibility and the interpretation of simulated evidence. It requires no physical robot or physics engine.

1. Open the [browser demonstration](https://icartpluk.github.io/project-terrain/).
2. Read the [simulation documentation](../simulation/README.md) for local setup and supported features.
3. Record the repository revision, selected scenario and observations. Distinguish observed software behavior from assumptions and conceptual requirements.
4. Use the [reproducibility guide](reproducibility.md) to document findings.

Independent reviewers can report documentation errors, reproducibility problems and limitations in [GitHub issues](https://github.com/icartpluk/project-terrain/issues). No physical safety or deployment claims follow from this model.

## Learning objectives

- Explain the difference between an abstract model and a physical system.
- Distinguish repeated playback of a fixed artifact from independent execution of the underlying model.
- Document observations, assumptions and limitations so another reader can assess the evidence.

Repeated playback checks consistency of the displayed artifact only. Independent reproduction requires a separate execution of the documented software at an identified revision; neither establishes physical safety.

## Run an independent experiment

From the repository root with Python 3.11 or newer (no third-party packages required):

```sh
python simulation/sim.py --output results/baseline
python simulation/start.py --seed 42 --maps 3 --fault-tick 2 --no-open --output results/seed-42.html
python -m unittest discover -s simulation -v
```

Record the exact revision (`git rev-parse HEAD` for a Git checkout), Python version and configuration. Repeat with a different output filename and compare results. The hosted dashboard is recorded playback, not independent execution. See the [model contract](model-contract.md) for interpretation and expected behavior.
