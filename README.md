# B78 Icons

A custom icon set for Home Assistant, drawn from photos of the actual devices in my home. The icons use the `b78:` prefix and work anywhere you can pick an icon: entities, cards, dashboards.

## Install

### HACS

1. HACS → three dots menu → **Custom repositories**
2. Add `https://github.com/bonello78/b78-icons`, type **Dashboard**
3. Install **B78 Icons** and reload the browser

### Manual

Copy `b78-icons.js` to `/config/www/` and add it as a dashboard resource:

```yaml
url: /local/b78-icons.js
type: module
```

## Usage

```yaml
icon: b78:icon-name
```

The colour follows the entity state like any MDI icon. The full list is below and in the icon picker.

## Icons

<!-- ICONS:START -->
| Icon | Name |
|---|---|
| <img src="icons/kartell-toobe.svg" width="32"> | `b78:kartell-toobe` |
| <img src="icons/kartell-fly.svg" width="32"> | `b78:kartell-fly` |
| <img src="icons/ikea-ps-2026.svg" width="32"> | `b78:ikea-ps-2026` |
| <img src="icons/terrario-luce.svg" width="32"> | `b78:terrario-luce` |
| <img src="icons/faretto-esterno.svg" width="32"> | `b78:faretto-esterno` |
| <img src="icons/ikea-rolfstorp.svg" width="32"> | `b78:ikea-rolfstorp` |
| <img src="icons/faretti-incasso.svg" width="32"> | `b78:faretti-incasso` |
| <img src="icons/gradino-led.svg" width="32"> | `b78:gradino-led` |
<!-- ICONS:END -->

## Adding an icon

Icons are single-colour SVGs on a 24×24 grid, one file per icon in `icons/`. Home Assistant fills paths with the nonzero rule, so holes must be drawn in the opposite direction to the outline around them. The file name becomes the icon name (`icons/boiler.svg` → `b78:boiler`).

From a photo:

```bash
pip install opencv-python-headless potracer
python3 tools/photo2svg.py photos/boiler.jpg icons/boiler.svg
npm run build
```

`photo2svg.py` crops the subject, centres it with a 1px margin and traces it. If the result looks wrong, try `--threshold 0-255`, `--invert` for a light subject on a dark background, or a higher `--min-area` to drop specks. A PNG with a transparent background gives the cleanest result.

## License

MIT
