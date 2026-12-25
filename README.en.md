<div align="center">

# Gallery Guide

3D indoor wayfinding for The Met Fifth Avenue and MoMA, in English and Chinese, built for phones

[**Open the site**](https://weisongzhuang.github.io/nyc-museum-guide/?lang=en) · [中文说明](README.md)

By [Weisong Zhuang](https://github.com/WeisongZhuang)

</div>

It is easy to get lost in these two museums. This site shows what is in each gallery, then walks you there step by step.

| Home | Find an artist | Full route | Step by step |
| :-: | :-: | :-: | :-: |
| ![Home](docs/en-home.jpg) | ![Where the Van Goghs are](docs/en-artist.jpg) | ![Route](docs/en-route.jpg) | ![Directions](docs/en-step.jpg) |

## Features

- **Search** artists, works and gallery numbers in English or Chinese, most famous first
- **Routes** drawn across floors on a 3D map, with elevator-only and fewer-rooms options
- **Directions** one step at a time. If you get lost, type the gallery number on the wall to replan
- **Facilities**: nearest restroom, exit, food and coat check
- **Saved works** arranged into one efficient route
- **Offline**: search and directions keep working after your first visit

It covers 370 reachable galleries and areas with 5,992 work entries at The Met, and 103 with 1,191 at MoMA.

## Run it locally

There is no backend and nothing to install.

```bash
git clone https://github.com/WeisongZhuang/nyc-museum-guide.git
cd nyc-museum-guide
python3 -m http.server 8000
```

Then open http://localhost:8000

## Make changes

1. Edit the files in `src/`. The page is `template.html`, and the floor plans are in `data.js`
2. Run `python3 build.py` to regenerate `index.html`
3. Raise the version number at the top of `sw.js` so returning visitors get the new version

To test, run `pip install playwright && playwright install chromium`, then `python3 tests/test_site.py`. It checks both languages and confirms that every open gallery can be reached, including by elevator only.

## How it works

Doorways, stairs and elevators form a graph, and Dijkstra's algorithm finds the shortest path. Turns are then merged into short sentences. Multi-stop tours start with the nearest gallery and use 2-opt to cut detours. The map uses [three.js](https://threejs.org/) and redraws only when something changes.

## Data and accuracy

- **Locations** come from the museums' public collection data of December 21–22, 2026: [metmuseum/openaccess](https://github.com/metmuseum/openaccess) and [MuseumofModernArt/collection](https://github.com/MuseumofModernArt/collection). They do not update automatically.
- **Rooms** are redrawn from the official floor plans. Doorways between neighboring Met galleries are inferred.
- **Hours** were checked on December 24, 2026. See [The Met](https://www.metmuseum.org/plan-your-visit) and [MoMA](https://www.moma.org/visit/) before you go.
- **Walking times** are estimates and have not been checked on site.
- **Images** show works made before 1917 and come from publicly available image collections.

## Author

**Weisong Zhuang** · [@WeisongZhuang](https://github.com/WeisongZhuang)

Concept, requirements and product direction. Code written with help from Claude.

## License

The code is under the [MIT License](LICENSE). Artwork images and the museums' collection data are not part of this project and are not covered by it. three.js is also under the MIT License, see [`lib/LICENSE.txt`](lib/LICENSE.txt).

## Disclaimer

This is an independent project, not affiliated with or endorsed by The Met or MoMA.
