<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo-dark.png">
    <img src="docs/logo.png" alt="B78 Icons" height="96">
  </picture>
</p>

# B78 Icons

Icons for Home Assistant drawn from photos of the actual lamps and devices in my home. MDI and the usual icon packs have a generic floor lamp; I wanted my Kartell Toobe to look like a Toobe on the dashboard. Every icon here started from a photo and was redrawn by hand on the 24 px grid.

They use the `b78:` prefix and work anywhere Home Assistant takes an icon: entities, cards, badges, the icon picker. Like MDI icons they are a single colour, so they follow the entity state.

![B78 Icons](docs/showcase.png)

## Install

### Marketplace / HACS

1. **Settings → Marketplace** (HACS on 2026.10 and older) → add `https://github.com/bonello78/b78-icons` as a custom repository of type **Dashboard**.
2. Install **B78 Icons**. The dashboard resource is registered for you.
3. Reload the browser. In the Companion app use **Settings → Companion app → Reset frontend cache**.

### Manual

Copy `b78-icons.js` to `/config/www/` and add it as a dashboard resource:

```yaml
url: /local/b78-icons.js
type: module
```

## Usage

```yaml
icon: b78:kartell-fly
```

Or set it on the entity: **Settings → Entities → the entity → Icon**, then type `b78:` to see the list.

If a card has its own `icon:` set, that one wins over the entity icon, so change it in the card too.

## Icons

<!-- ICONS:START -->
| Icon | Name | Drawn from |
|---|---|---|
| <img src="icons/kartell-toobe.svg" width="32"> | `b78:kartell-toobe` | Kartell Toobe floor lamp |
| <img src="icons/kartell-fly.svg" width="32"> | `b78:kartell-fly` | Kartell FL/Y pendant |
| <img src="icons/kartell-bourgie.svg" width="32"> | `b78:kartell-bourgie` | Kartell Bourgie table lamp |
| <img src="icons/ikea-ps-2026.svg" width="32"> | `b78:ikea-ps-2026` | IKEA PS 2026 floor lamp |
| <img src="icons/ikea-rolfstorp.svg" width="32"> | `b78:ikea-rolfstorp` | IKEA ROLFSTORP under-cabinet light |
| <img src="icons/recessed-spotlights.svg" width="32"> | `b78:recessed-spotlights` | Recessed ceiling spotlights |
| <img src="icons/outdoor-floodlight.svg" width="32"> | `b78:outdoor-floodlight` | Outdoor LED floodlight on a U bracket |
| <img src="icons/led-step-light.svg" width="32"> | `b78:led-step-light` | LED strip along an outdoor step |
| <img src="icons/terrarium-lamp.svg" width="32"> | `b78:terrarium-lamp` | Turtle tank with a gooseneck basking lamp |
| <img src="icons/bankers-lamp.svg" width="32"> | `b78:bankers-lamp` | Brass banker's lamp with a glass shade |
| <img src="icons/flos-parentesi.svg" width="32"> | `b78:flos-parentesi` | Flos Parentesi floor-to-ceiling lamp |
| <img src="icons/flos-arco.svg" width="32"> | `b78:flos-arco` | Flos Arco floor lamp |
| <img src="icons/lampe-de-marseille.svg" width="32"> | `b78:lampe-de-marseille` | Le Corbusier's Lampe de Marseille wall lamp |
| <img src="icons/artemide-tolomeo.svg" width="32"> | `b78:artemide-tolomeo` | Artemide Tolomeo desk lamp |
| <img src="icons/martinelli-pipistrello.svg" width="32"> | `b78:martinelli-pipistrello` | Martinelli Luce Pipistrello by Gae Aulenti |
<!-- ICONS:END -->

## Request an icon

Open an [icon request](https://github.com/bonello78/b78-icons/issues/new?template=icon_request.yml) with a photo of the device. A product photo on a plain background works best. Say what the entity is for, so the icon reads right at 24 px.

## Adding an icon yourself

Icons are single-colour SVGs on a 24×24 grid, one file per icon in `icons/`. The file name becomes the icon name (`icons/boiler.svg` → `b78:boiler`). Home Assistant fills paths with the nonzero rule, so a hole has to be drawn in the opposite direction to the outline around it.

From a photo:

```bash
pip install opencv-python-headless potracer
python3 tools/photo2svg.py photos/boiler.jpg icons/boiler.svg
npm run build
```

`photo2svg.py` crops the subject, centres it with a 1 px margin and traces it. Try `--threshold 0-255` if the result looks wrong, `--invert` for a light subject on a dark background, or a higher `--min-area` to drop specks. A PNG with a transparent background gives the cleanest trace. Transparent or very detailed objects trace badly and are easier to draw by hand.

`npm run build` writes `b78-icons.js`. `python3 tools/brand.py` (needs `cairosvg`) rebuilds the logo, the showcase and the social preview in `docs/`.

## License

MIT
