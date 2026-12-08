# How to update the site

All content (hotels, B&Bs, restaurants, activities, hikes, day trips, history) lives in `data.py`.
Layout and style are in `template.html`.

1. Edit `_src/data.py`
2. Run `python3 _src/build.py` → rewrites `index.html`
3. Commit and push: GitHub Pages publishes it.

The site picks the winter or summer activities automatically by date.
