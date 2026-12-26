# How to Add Future MSc Projects, Hackathons & Achievements

Everything in this repository is designed to stay clean and easy to update in minutes — **even without touching SVGs** if you are in a rush.

---

## Option 1 — Quickest Way (Edit `README.md` directly on GitHub)

Add a simple Markdown table under `<h2>Selected Projects</h2>` or a new `<h2>MSc &amp; Hackathons</h2>` section directly in the GitHub web editor:

```markdown
<h2>MSc Projects &amp; Hackathons</h2>

| Project | Category | Summary | Stack | Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **[Project Name](https://live-link.com)** | Hackathon · 2027 | One-line summary of what you built and why it mattered. | Python · FastAPI | Winner / Finalist |
| **[Coursework Title](https://github.com/user/repo)** | MSc Bristol | Quantitative analysis or ML model description. | R · Python · SQL | Distinction |
```

You can edit `README.md` right inside GitHub, click **Commit changes**, and it updates immediately.

---

## Option 2 — Add Matching Apple-Style SVG Cards (Like the Current Grid)

This repo includes the exact generator script at [`scripts/generate_assets.py`](scripts/generate_assets.py).

### Step 1 — Add a project entry in `scripts/generate_assets.py`

Open `scripts/generate_assets.py`, scroll to `PROJECTS = [`, and add a new tuple:

```python
    ("proj-bristol-quant", "MSC BRISTOL · 2027", "Portfolio Risk Model", [
        "Built a Monte Carlo & VaR simulation engine",
        "evaluating multi-asset portfolios across",
        "historical stress scenarios.",
    ], "Python · NumPy · Pandas", "MSC PROJ", GLYPHS["pulse"]),
```

**Available built-in icons (`GLYPHS`):**
`eye` · `db` · `radar` · `home` · `shield` · `award` · `news` · `pulse` · `train` · `plane` · `terminal` · `globe`

*(Keep each of the 3 description lines under ~45 characters so text never crowds the card edge.)*

### Step 2 — Regenerate all SVGs (Light & Dark automatically!)

```bash
python3 scripts/generate_assets.py
```

The script automatically XML-validates every SVG and rebuilds both `-light.svg` and `-dark.svg` versions.

### Step 3 — Place 2 cards side-by-side in `README.md`

Wrap the pair inside `<p>` with `width="49.2%"`:

```html
<p>
  <a href="https://github.com/your-link">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="readme-assets/proj-bristol-quant-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="readme-assets/proj-bristol-quant-light.svg" />
      <img alt="Portfolio Risk Model" src="readme-assets/proj-bristol-quant-light.svg" width="49.2%" />
    </picture>
  </a>&nbsp;<!-- paste second card right here -->
</p>
```

*(Tip: Always keep projects in **pairs of 2** so the 2-column grid stays balanced! If you have a live URL, wrap `<picture>...</picture>` inside `<a href="URL">...</a>` to make the whole card clickable.)*

### Step 4 — Update the Hero KPI number (optional)

In `hero_svg()` inside `scripts/generate_assets.py`, bump `("12+", "Projects Built", 168)` whenever you hit a new milestone.

### Step 5 — Commit & Push

```bash
git add README.md readme-assets/ scripts/generate_assets.py
git commit -m "Add new MSc / hackathon project"
git push origin main
```

---

## Tip for Publishing on Her Own GitHub Profile

When Nimisha wants this live on her own GitHub profile page:
1. Create a **public** repository on her GitHub account named **exactly** `<her-username>/<her-username>`.
2. Copy `README.md`, `readme-assets/`, `scripts/`, and `HOW_TO_UPDATE.md` into it.
3. GitHub will automatically display it at the top of her profile!
