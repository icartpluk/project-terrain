# Project TERRAIN

A lightweight deterministic grid simulation for studying reproducibility, abstract navigation and scripted fault responses in education and software research. Simulation only; not physical hardware validation.

## Video demonstration

[Watch the 48-second TERRAIN demonstration on YouTube](https://youtube.com/shorts/B3B9RpvBM-4), then [try the live simulation](https://icartpluk.github.io/project-terrain/) or [edit a custom map](https://icartpluk.github.io/project-terrain/editor.html). The video illustrates simulated navigation and scripted fault responses, not physical hardware validation.

## Free teacher resources

**[Download the Grade 8 STEM teacher package (PDF)](docs/TERRAIN_Grade8_STEM_Teacher_Package.pdf)** — a state-neutral 45-minute lesson, printable worksheets, answer key, offline activity and science-fair extension. No coding or robotics hardware required.

## Interactive map editor

Open the [map editor](https://icartpluk.github.io/project-terrain/editor.html) from the dashboard on desktop or mobile. Place the start and destination, toggle obstacles and inspect the generated route. Choose normal navigation, link loss, E-stop or unauthorized command and press **Play**. During playback you can also trigger a simulated fault. **Reset** rewinds the current map. [Editing and JSON file controls](simulation/README.md) work locally in your browser.

To preview both Pages documents locally, run `python presentation/build_site.py` and then `python -m http.server --directory _site`. Visit http://localhost:8000/. The standalone dashboard build remains available separately.

## Research and educational use

TERRAIN's public grid simulator offers a lightweight environment for studying abstract navigation, reproducibility and scripted fault responses without specialized hardware or a high-fidelity physics engine. It is intended for educational exploration and independent technical review, not physical deployment or safety certification.

The research documentation distinguishes conceptual safety requirements from demonstrated simulated behavior. The original proposal and scope limitations remain preserved below.

- [Live browser demonstration](https://icartpluk.github.io/project-terrain/)
- [Simulation instructions](simulation/README.md)
- [Independent engineering review discussion](https://github.com/icartpluk/project-terrain/issues/23)
- [Custom-seed discussion](https://github.com/icartpluk/project-terrain/issues/31)

## Watch the grid simulation
On Windows, double-click **START-DEMO.bat** after downloading and extracting the repository. Or run `python simulation/start.py` on any platform to generate the operations dashboard at `results/operations-dashboard.html` and open it in your browser. Python 3.11 or newer is required to generate it; the resulting HTML file opens on its own without Python. For the full-featured replay with seeded maps, map editing and limited-view exploration, run `python simulation/start.py --detailed-replay`. See [local run instructions and controls](simulation/README.md). No third-party packages are required.

The detailed replay includes a limited-view exploration panel. It advances through deterministic, precomputed observation frames, marks unseen cells with `?`, and uses abstract grid cells and a scripted map change. It does not model real sensors, physical obstacle motion, or robot control.

## Operations dashboard

**[Open the live dashboard](https://icartpluk.github.io/project-terrain/)** on desktop or mobile.

The default launcher uses [`presentation/index.html`](presentation/index.html), a responsive operations dashboard generated from the deterministic Python model. Select the original grid or a seeded environment, then inspect the recorded result for each scenario. The browser displays precomputed results; it does not generate maps, plan routes, or invent fault behavior. Rebuild the checked-in page after changing the simulator with `python presentation/build.py` (use `--seed` and `--maps` to choose a repeatable seed bank). The dashboard remains an inert software demonstration: it does not model hardware capability, sensors, actuators, physical stopping, or safety certification.

## Research and teaching guides
- [Researcher quick start](docs/researcher-guide.md)
- [Model contract and expected behavior](docs/model-contract.md)
- [Educator guide](docs/educator-guide.md)
- [Reproducibility and citation guidance](docs/reproducibility.md)

## Project documents
- [Original proposal — preserved wording](docs/original-proposal.md)
- [Mission and feasibility](docs/mission-and-feasibility.md)
- [Robotic system requirements](docs/robotics-requirements.md)
- [Independent safety and cybersecurity](docs/safety-and-cybersecurity.md)
- [Simulation and validation plan](docs/simulation-plan.md)
- [Safety validation gates](docs/safety-validation-gates.md)
- [Development status and next steps](docs/development-status.md)

## Scope and safeguards
The project is limited to conceptual design, safety engineering, simulation, and controlled demonstrations. Any real nuclear-material recovery would require authorization, nuclear-safety specialists, radiation protection, physical security, and applicable international and domestic legal compliance. The project does not provide procedures for accessing, extracting, transporting, or processing nuclear material.

## Long-term application
Technology proven in safe terrestrial testbeds could inform robotic excavation and infrastructure preparation for Mars.

## Attribution
Concept developed through discussions with the project originator; technical assumptions require independent verification.
