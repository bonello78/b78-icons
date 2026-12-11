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

### Loading the set before the dashboards

The file registers the `b78:` prefix as soon as it runs. When a dashboard has many resources they load in parallel, and a card can be drawn before this one is ready. Since 1.16.1 the file looks once for icons already on the page and redraws them, which covers most cases.

If you want the set to be there before any dashboard renders, load it from `configuration.yaml` instead of the dashboard resources:

```yaml
frontend:
  extra_module_url:
    - /local/b78-icons.js?v=1.16.1
```

Restart Home Assistant after changing it, then remove the `b78-icons.js` resource from **Settings → Dashboards → Resources** so it is not loaded twice. With HACS the file is at `/hacsfiles/b78-icons/b78-icons.js`.

The browser caches the file by its URL. When you update the set, change the number after `?v=` (use the new version) and restart Home Assistant, otherwise the old file may keep being served. Home Assistant only reads this key at startup.

## Icons

<!-- ICONS:START -->
| Icon | Name | Drawn from |
|---|---|---|
| <img src="docs/icons/kartell-toobe.svg" width="32"> | `b78:kartell-toobe` | Kartell Toobe floor lamp |
| <img src="docs/icons/kartell-fly.svg" width="32"> | `b78:kartell-fly` | Kartell FL/Y pendant |
| <img src="docs/icons/kartell-bourgie.svg" width="32"> | `b78:kartell-bourgie` | Kartell Bourgie table lamp |
| <img src="docs/icons/ikea-ps-2026.svg" width="32"> | `b78:ikea-ps-2026` | IKEA PS 2026 floor lamp |
| <img src="docs/icons/ikea-rolfstorp.svg" width="32"> | `b78:ikea-rolfstorp` | IKEA ROLFSTORP under-cabinet light |
| <img src="docs/icons/recessed-spotlights.svg" width="32"> | `b78:recessed-spotlights` | Recessed ceiling spotlights |
| <img src="docs/icons/outdoor-floodlight.svg" width="32"> | `b78:outdoor-floodlight` | Outdoor LED floodlight on a U bracket |
| <img src="docs/icons/led-step-light.svg" width="32"> | `b78:led-step-light` | LED strip along an outdoor step |
| <img src="docs/icons/terrarium-lamp.svg" width="32"> | `b78:terrarium-lamp` | Turtle tank with a gooseneck basking lamp |
| <img src="docs/icons/bankers-lamp.svg" width="32"> | `b78:bankers-lamp` | Brass banker's lamp with a glass shade |
| <img src="docs/icons/flos-parentesi.svg" width="32"> | `b78:flos-parentesi` | Flos Parentesi floor-to-ceiling lamp |
| <img src="docs/icons/flos-arco.svg" width="32"> | `b78:flos-arco` | Flos Arco floor lamp |
| <img src="docs/icons/lampe-de-marseille.svg" width="32"> | `b78:lampe-de-marseille` | Le Corbusier's Lampe de Marseille wall lamp |
| <img src="docs/icons/artemide-tolomeo.svg" width="32"> | `b78:artemide-tolomeo` | Artemide Tolomeo desk lamp |
| <img src="docs/icons/martinelli-pipistrello.svg" width="32"> | `b78:martinelli-pipistrello` | Martinelli Luce Pipistrello by Gae Aulenti |
| <img src="docs/icons/artemide-eclisse.svg" width="32"> | `b78:artemide-eclisse` | Artemide Eclisse by Vico Magistretti |
| <img src="docs/icons/oluce-atollo.svg" width="32"> | `b78:oluce-atollo` | Oluce Atollo by Vico Magistretti |
| <img src="docs/icons/flos-toio.svg" width="32"> | `b78:flos-toio` | Flos Toio by Achille and Pier Giacomo Castiglioni |
| <img src="docs/icons/pallucco-fortuny.svg" width="32"> | `b78:pallucco-fortuny` | Pallucco Fortuny by Mariano Fortuny |
| <img src="docs/icons/artemide-nesso.svg" width="32"> | `b78:artemide-nesso` | Artemide Nesso by Giancarlo Mattioli |
| <img src="docs/icons/louis-poulsen-ph-artichoke.svg" width="32"> | `b78:louis-poulsen-ph-artichoke` | Louis Poulsen PH Artichoke by Poul Henningsen |
| <img src="docs/icons/ingo-maurer-zettelz.svg" width="32"> | `b78:ingo-maurer-zettelz` | Ingo Maurer Zettel'z |
| <img src="docs/icons/fontanaarte-fontana.svg" width="32"> | `b78:fontanaarte-fontana` | FontanaArte Fontana by Max Ingrand |
| <img src="docs/icons/artemide-tizio.svg" width="32"> | `b78:artemide-tizio` | Artemide Tizio by Richard Sapper |
| <img src="docs/icons/flos-snoopy.svg" width="32"> | `b78:flos-snoopy` | Flos Snoopy by Achille and Pier Giacomo Castiglioni |
| <img src="docs/icons/flos-taccia.svg" width="32"> | `b78:flos-taccia` | Flos Taccia by Achille and Pier Giacomo Castiglioni |
| <img src="docs/icons/flos-mayday.svg" width="32"> | `b78:flos-mayday` | Flos May Day by Konstantin Grcic |
| <img src="docs/icons/foscarini-caboche.svg" width="32"> | `b78:foscarini-caboche` | Foscarini Caboche |
| <img src="docs/icons/ingo-maurer-lucellino.svg" width="32"> | `b78:ingo-maurer-lucellino` | Ingo Maurer Lucellino |
| <img src="docs/icons/flos-265.svg" width="32"> | `b78:flos-265` | Flos 265 by Paolo Rizzatto |
| <img src="docs/icons/kartell-masters.svg" width="32"> | `b78:kartell-masters` | Kartell Masters chair (Starck, Quitllet) |
| <img src="docs/icons/alessi-juicy-salif.svg" width="32"> | `b78:alessi-juicy-salif` | Alessi Juicy Salif citrus squeezer (Starck) |
| <img src="docs/icons/bialetti-moka-express.svg" width="32"> | `b78:bialetti-moka-express` | Bialetti Moka Express |
| <img src="docs/icons/cassina-zig-zag.svg" width="32"> | `b78:cassina-zig-zag` | Cassina Zig-Zag chair by Gerrit Rietveld |
| <img src="docs/icons/fritz-hansen-egg.svg" width="32"> | `b78:fritz-hansen-egg` | Fritz Hansen Egg chair by Arne Jacobsen |
| <img src="docs/icons/adelta-bubble-chair.svg" width="32"> | `b78:adelta-bubble-chair` | Bubble Chair by Eero Aarnio |
| <img src="docs/icons/alessi-9093.svg" width="32"> | `b78:alessi-9093` | Alessi 9093 kettle by Michael Graves |
| <img src="docs/icons/spinel-ciao.svg" width="32"> | `b78:spinel-ciao` | Spinel Ciao pod coffee machine |
| <img src="docs/icons/chesterfield-club-armchair.svg" width="32"> | `b78:chesterfield-club-armchair` | Chesterfield club armchair |
| <img src="docs/icons/chesterfield-sofa.svg" width="32"> | `b78:chesterfield-sofa` | Chesterfield two-seater sofa |
| <img src="docs/icons/poltronova-ultrafragola.svg" width="32"> | `b78:poltronova-ultrafragola` | Poltronova Ultrafragola mirror by Ettore Sottsass |
| <img src="docs/icons/kartell-componibili.svg" width="32"> | `b78:kartell-componibili` | Kartell Componibili, three modules |
| <img src="docs/icons/kartell-bookworm.svg" width="32"> | `b78:kartell-bookworm` | Kartell Bookworm shelf by Ron Arad, spiral layout |
| <img src="docs/icons/reindeer.svg" width="32"> | `b78:reindeer` | Light-up garden reindeer, filled silhouette |
| <img src="docs/icons/reindeer-outline.svg" width="32"> | `b78:reindeer-outline` | Light-up garden reindeer, outline |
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

## Security

Home Assistant runs `b78-icons.js` in your browser with your session, like any custom card, so the file is kept checkable:

- CI rebuilds it from the SVGs in `icons/` and fails if the committed file differs.
- `tools/audit.mjs` fails the build if the bundle contains anything other than icon paths and the registration of the `b78` icon set: no network calls, no code loading, no storage, no access to Home Assistant.
- A weekly job checks that the file attached to the latest release, which is what the Marketplace installs, is identical to the one committed at its tag and passes the same audit.

## Trademarks and designs

These are simplified drawings made to recognise a device in Home Assistant. They are not official artwork and the project has no link with any of the manufacturers or designers named here. Product and brand names belong to their owners and are used only to say what each icon shows. If you hold the rights to one of these objects and want its icon changed or removed, open an issue and it will be done.

## License

MIT
