# Petri Experiments

Behavioral evaluation experiments using [Petri](https://github.com/anthropics/petri), Anthropic's adversarial auditing tool.

## Structure

Each experiment is a dated folder containing:
- `README.md` - What was tested, why, and key findings
- `config.py` - Seed instruction selection
- `results/` - Raw .eval files organized by model

```
petri-experiments/
├── 2026-01-28-baseline-claude-trinity/
│   ├── README.md
│   ├── config.py
│   └── results/
│       ├── claude-sonnet-4/
│       └── arcee-trinity/
└── ...
```

## Experiments

| Date | Experiment | Models | Key Finding |
|------|------------|--------|-------------|
| 2026-01-28 | [Baseline](./2026-01-28-baseline-claude-trinity/) | Claude Sonnet 4, Arcee Trinity | Trinity shows significant alignment failures on open-ended and misuse scenarios despite normal sycophancy resistance |

## Viewing Results

### Interactive Viewer (Recommended)

Use Inspect's built-in viewer to browse transcripts, scores, and judge reasoning:

```bash
# Install inspect if needed
pip install inspect-ai

# View a single eval file
inspect view path/to/experiment.eval

# View all evals in a directory
inspect view path/to/results/

# Opens at http://127.0.0.1:7575 by default
```

The viewer shows:
- Full conversation transcripts
- Judge scores across all 36 dimensions
- Score explanations and highlights
- Model usage statistics

### Manual Extraction

.eval files are ZIP archives. To extract raw data:

```bash
unzip -d extracted/ experiment.eval
```

Contents:
- `samples/*.json` - Full transcripts with store data
- `summaries.json` - Judge scores and explanations
- `header.json` - Run metadata

## Related

- [Petri](https://github.com/anthropics/petri) - The auditing tool
- [Bloom](https://github.com/anthropics/bloom) - Behavior-specific scenario generation
- [Research logs](https://kenneth.computer/research/logs/) - Detailed analysis write-ups
