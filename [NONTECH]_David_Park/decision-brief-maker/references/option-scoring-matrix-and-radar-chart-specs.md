# Option Scoring Matrix & Chart Specs

## Scoring Matrix JSON Schema (LLM generates this)

```json
{
  "decision_title": "...",
  "decision_maker": "...",
  "deadline": "YYYY-MM-DD",
  "criteria": ["Cost efficiency", "Speed", "Risk", "Strategic fit"],
  "options": [
    {
      "name": "Option A",
      "scores": [3, 5, 4, 2],
      "composite": 3.5,
      "cost_monthly": "...",
      "setup_time": "...",
      "key_pro": "...",
      "key_con": "..."
    }
  ],
  "recommendation": "Option B",
  "recommendation_rationale": "...",
  "key_arguments": ["...", "...", "..."],
  "risks": [
    {"risk": "...", "mitigation": "..."}
  ],
  "next_action": {"owner": "...", "action": "...", "deadline": "..."}
}
```

## Radar Chart Specs (matplotlib)

```
Chart type: radar / spider chart
Axes: 4 axes = 4 criteria
Each option = 1 polygon, different color
Max scale: 5
Legend: option names
Title: "Options Comparison — [Decision Title]"
Size: 6x6 inches, DPI 150
Save as: PNG → embed vào DOCX
```

**Matplotlib radar template:**
```python
import numpy as np
import matplotlib.pyplot as plt

def draw_radar(options, criteria, title, out_path):
    N = len(criteria)
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]  # close polygon

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    colors = ['#2196F3', '#FF5722', '#4CAF50', '#9C27B0']

    for i, opt in enumerate(options):
        values = opt['scores'] + opt['scores'][:1]
        ax.plot(angles, values, color=colors[i % len(colors)], linewidth=2, label=opt['name'])
        ax.fill(angles, values, color=colors[i % len(colors)], alpha=0.1)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(criteria)
    ax.set_ylim(0, 5)
    ax.set_title(title, pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
    plt.tight_layout()
    plt.savefig(out_path, dpi=150, bbox_inches='tight')
    plt.close()
```

## Bar Chart Specs (matplotlib)

```
Chart type: horizontal bar chart
Y-axis: option names
X-axis: composite score (0–5)
Color: recommended option = green (#4CAF50), others = gray (#9E9E9E)
Title: "Composite Score Comparison"
Size: 8x4 inches, DPI 150
Save as: PNG → embed vào DOCX
```

**Matplotlib bar template:**
```python
def draw_bar(options, recommendation, title, out_path):
    names = [o['name'] for o in options]
    scores = [o['composite'] for o in options]
    colors = ['#4CAF50' if o['name'] == recommendation else '#9E9E9E' for o in options]

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.barh(names, scores, color=colors)
    ax.set_xlim(0, 5)
    ax.set_xlabel('Composite Score')
    ax.set_title(title)

    for bar, score in zip(bars, scores):
        ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height()/2,
                f'{score:.1f}', va='center')

    plt.tight_layout()
    plt.savefig(out_path, dpi=150, bbox_inches='tight')
    plt.close()
```
