# Creative AI Engine

A prototype "creative AI" that generates **ideas**, **visual art briefs**, **poems, prose and scripts**, **music sketches** and **scientific concepts** from a short prompt.
It comes with a REST API (Flask) and a web UI (Tailwind CSS), and its architecture is built from PyTorch modules: divergent thinking, analogical reasoning and combinatorial innovation.

[![Try it in your browser](https://img.shields.io/badge/Live%20demo-GitHub%20Pages-2ea44f?logo=githubpages&logoColor=white)](https://ghostland-dev.github.io/creative-ai-engine/)
[![Showcase](https://img.shields.io/badge/All%20projects-GitHub%20Pages-blue)](https://ghostland-dev.github.io/opencv-projects/)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![License](https://img.shields.io/badge/license-MIT-green)
[![Author](https://img.shields.io/badge/Author-Ismail%20Mouyahada-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ismail-mouyahada)

> **Status: prototype.** The PyTorch networks are wired in but **not trained**. Text comes from curated vocabularies and templates, and the networks plus random sampling choose how they are combined. The scores (creativity, novelty, feasibility…) are illustrative, not measured. It is a base for experimenting with the architecture, not a trained generative model.

---

## Try it

**In your browser:** [ghostland-dev.github.io/creative-ai-engine](https://ghostland-dev.github.io/creative-ai-engine/). Pick one of the 5 generators (Ideas, Visual art, Writing, Music, Science), write a prompt or press **Surprise me**, and results stack up in a feed with score bars, copy and rating buttons. A daily challenge and XP / badges come with it.
PyTorch can't run in the browser, so on GitHub Pages the sample prompts show real outputs the engine generated earlier (`site/samples.json`, labelled *offline preview*). Run it locally (below) to generate from your own prompts: the same page then talks to the live engine.

**Locally with Docker:**

```bash
git clone https://github.com/ghostland-dev/creative-ai-engine.git
cd creative-ai-engine
docker build -t creative-ai-engine .
docker run -p 7860:7860 creative-ai-engine     # http://localhost:7860
```

**Locally with Python (3.10+):**

```bash
pip install -r requirements.txt
python run.py --api            # web UI + API on http://localhost:5000
python run.py --demo           # command-line demo
python run.py --interactive    # interactive prompt
python run.py --test           # run the test suite
```

## Examples

**Poetry:** `POST /api/art/textual {"prompt": "The moon in the water", "genre": "poetry"}`

```
I look at The moon in the water
And in that long gaze
I find time
Which carries me somewhere dramatic
```

**Visual art:** `POST /api/art/generate {"prompt": "The ocean and the stars", "style": "surrealist"}`

> *This surrealist work explores the theme of 'The ocean and the stars' through waves, deep blue, movement. The artist uses collage, automatism to evoke strangeness, dream.*

**Science:** `POST /api/science/generate {"research_area": "Quantum entanglement in biology", "domain": "physics", "innovation_level": "breakthrough"}` returns a title, a description, a hypothesis, a methodology, potential applications, challenges and an evidence level.

## Architecture

| Module | What it does |
|---|---|
| `creative_ai_model.py` | `CreativeAIModel`: idea generation with three `nn.Module`s (`DivergentThinkingModule`, `AnalogicalReasoningModule`, `CombinatorialInnovationModule`), a `CreativeMemory` and a feedback hook |
| `art_generation_module.py` | Visual art (8 styles × 6 media), text (poetry, prose, script) and music (classical, jazz, electronic) |
| `scientific_innovation_module.py` | Knowledge base for 10 scientific domains, theory/hypothesis/application generators, 4 innovation levels |
| `api_server.py` | Flask REST API + web UI (`site/index.html`) |
| `site/` | Web UI (also published on GitHub Pages), sample outputs, shared XP kit |
| `scripts/make_samples.py` | Regenerates `site/samples.json` from the engine |
| `run.py` | CLI entry point (`--api`, `--demo`, `--interactive`, `--test`, `--check-deps`) |
| `config.py` | Model and generation settings |

## API

| Method | Endpoint | JSON body |
|---|---|---|
| `GET` | `/api/health` | – |
| `POST` | `/api/ideas/generate` | `context`, `domain` (`general`, `technology`, `art`, `science`, `business`), `num_ideas` |
| `POST` | `/api/art/generate` | `prompt`, `style` (`abstract`, `realistic`, `impressionist`, `surrealist`…), `medium` (`digital`, `painting`…) |
| `POST` | `/api/art/textual` | `prompt`, `genre` (`poetry`, `prose`, `script`) |
| `POST` | `/api/art/musical` | `prompt`, `genre` (`classical`, `jazz`, `electronic`) |
| `POST` | `/api/science/generate` | `research_area`, `domain` (`physics`, `biology`, `chemistry`, `ai_computer`, `medicine`…), `innovation_level` (`incremental`, `moderate`, `breakthrough`, `revolutionary`) |
| `POST` | `/api/feedback` | `output_id`, `feedback_score` (0–1), `feedback_text` |
| `GET` | `/api/domains` | – lists every accepted value |

```bash
curl -X POST http://localhost:7860/api/ideas/generate \
     -H "Content-Type: application/json" \
     -d '{"context": "How can we make cities more sustainable?", "domain": "technology", "num_ideas": 3}'
```

## Roadmap

- Plug in a pre-trained language model (for example a small instruction-tuned LLM) for the text outputs.
- Train the scoring networks on human ratings collected through `/api/feedback`.
- Persist the creative memory in SQLite.

## Tech stack

Python · PyTorch · Flask · NumPy · Tailwind CSS · Docker

## License

[MIT](LICENSE)

---

## Author

**Ismail Mouyahada**, software engineer and DevOps engineer: CI/CD, Kubernetes, cloud platforms and open-source security tools. Open to DevOps, platform engineering and software roles.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ismail--mouyahada-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ismail-mouyahada)
[![GitHub](https://img.shields.io/badge/GitHub-ghostland--dev-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ghostland-dev)
[![Website](https://img.shields.io/badge/Website-ismail--mouyahada.com-111111?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.ismail-mouyahada.com)
