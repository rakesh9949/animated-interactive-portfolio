# animated-interactive-portfolio

Rakesh Vilasagaram's animated, interactive portfolio: a single static page with no build step.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The whole site: HTML, CSS and JavaScript in one file |
| `img/p2.jpg` | The illustrated portrait used on the opening screen |
| `assets/originals/p2.jpg` | The original photo the illustration was made from (not loaded by the site) |
| `tools/illustrate.py` | Script that turns a photo into the illustrated style, keeping the face detailed |

## Run it locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000.

## Features

- Opening screen with falling autumn leaves that react to the mouse and click bursts
- Typewriter role line, and an illustrated portrait that paints in and tilts in 3D
- Internship timeline that fills as you scroll
- Project cards with filters, hover tilt and a details pop-up
- Skills explorer tabs, certifications, and a copy-email contact button
- Light and dark themes; animations switch off for visitors who prefer reduced motion

## Regenerating the illustration

```bash
pip install opencv-python-headless numpy
python3 tools/illustrate.py assets/originals/p2.jpg img/p2.jpg 500,735,150,195
```

The last argument is an ellipse (centre x, centre y, radius x, radius y) around the face, measured on the photo after it's resized to 1200px wide.
