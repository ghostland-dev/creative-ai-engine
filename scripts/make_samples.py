"""
Build site/samples.json: real outputs of the engine for the sample prompts shown in the UI.
The GitHub Pages demo shows them as an offline preview when the API server isn't reachable.

    python scripts/make_samples.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import api_server  # noqa: E402

SAMPLES = {
    "ideas": [
        {"label": "Reduce food waste in cities", "body": {"context": "Reduce food waste in cities", "domain": "technology", "num_ideas": 4}},
        {"label": "A board game for remote teams", "body": {"context": "A board game for remote teams", "domain": "business", "num_ideas": 4}},
        {"label": "Make museums exciting for teenagers", "body": {"context": "Make museums exciting for teenagers", "domain": "art", "num_ideas": 4}},
    ],
    "visual": [
        {"label": "A glass lighthouse in a storm", "body": {"prompt": "A glass lighthouse in a storm", "art_type": "visual", "style": "surrealist", "medium": "digital"}},
        {"label": "Morning market in Marrakech", "body": {"prompt": "Morning market in Marrakech", "art_type": "visual", "style": "impressionist", "medium": "painting"}},
        {"label": "Silence after the rain", "body": {"prompt": "Silence after the rain", "art_type": "visual", "style": "abstract", "medium": "photography"}},
    ],
    "writing": [
        {"label": "The ocean remembers every ship", "body": {"prompt": "The ocean remembers every ship", "genre": "poetry"}},
        {"label": "A robot learns to bake bread", "body": {"prompt": "A robot learns to bake bread", "genre": "prose"}},
        {"label": "Two astronauts argue about coffee", "body": {"prompt": "Two astronauts argue about coffee", "genre": "script"}},
    ],
    "music": [
        {"label": "Sunrise over the desert", "body": {"prompt": "Sunrise over the desert", "genre": "classical"}},
        {"label": "Rainy night in a jazz club", "body": {"prompt": "Rainy night in a jazz club", "genre": "jazz"}},
        {"label": "Neon city chase", "body": {"prompt": "Neon city chase", "genre": "electronic"}},
    ],
    "science": [
        {"label": "Self-healing concrete", "body": {"research_area": "Self-healing concrete", "innovation_level": "moderate", "domain": "chemistry"}},
        {"label": "Gut bacteria and mood", "body": {"research_area": "Gut bacteria and mood", "innovation_level": "breakthrough", "domain": "biology"}},
        {"label": "AI that explains its own mistakes", "body": {"research_area": "AI that explains its own mistakes", "innovation_level": "moderate", "domain": "ai_computer"}},
    ],
}
ENDPOINT = {"ideas": "/api/ideas/generate", "visual": "/api/art/generate", "writing": "/api/art/textual",
            "music": "/api/art/musical", "science": "/api/science/generate"}

client = api_server.app.test_client()
out = {}
for kind, items in SAMPLES.items():
    out[kind] = []
    for item in items:
        r = client.post(ENDPOINT[kind], json=item["body"])
        assert r.status_code == 200, (kind, r.json)
        out[kind].append({"label": item["label"], "body": item["body"], "response": r.json})
with open(os.path.join(ROOT, "site", "samples.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)
print("saved site/samples.json")
