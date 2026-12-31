<div align="center">

# Shiji Atlas · 史记舆图跟读

**Read Sima Qian’s *Records of the Grand Historian* with a map that follows the text.**

[Live demo (open-source edition)](https://duliangang.github.io/shiji-atlas/?v=7&s=5) · [Read Xiang Yu online](https://jsrh.world/shiji/7.html) · [Explore the atlas](https://jsrh.world/en/) · [Run locally](#run-locally) · [简体中文](README.md)

</div>

![Scroll through Xiang Yu’s story as the map follows the action from Julu to Guangwu](docs/screenshots/follow.webp)

> 韩信乃从齐往，刘贾军从寿春并行，屠城父，至垓下。
>
> — *Shiji*, volume 7, the annals of Xiang Yu

Where did the armies meet? Open section 10 and follow Liu Jia from Shouchun (寿春) through Chengfu (城父) to Gaixia (垓下). The map switches to 202 BCE. Select a place to center it, then scroll on to the night Xiang Yu heard the songs of Chu.

[![The Chinese text beside a map of 202 BCE showing Shouchun, Chengfu and Gaixia](docs/screenshots/reading.webp)](docs/screenshots/reading.webp)

Shiji Atlas is a static reader built with HTML, CSS and JavaScript. **The reader interface and the source text are in Chinese.** No build step, database, API key or frontend package installation is required.

## Two more ways into the book

### Start with a place

Choose **江东 · 楚吴越** in the Regions tab (地域). The spotlight brings the lower Yangtze area into view. Select a red marker or a chronological entry to read the passage it refers to.

[![The Jiangdong spotlight with historical place markers and a chronological list of passages](docs/screenshots/jiangdong.webp)](docs/screenshots/jiangdong.webp)

### Follow a person across volumes

Open the relationship graph (关系图) and select Xiang Yu (项羽). Follow a line to Fan Zeng (范增) or Liu Bang (刘邦). Each selection brings a different set of relationships and passages into focus. Choose a passage to return to the map.

[![Xiang Yu at the center of the Chu–Han network with linked passages on the right](docs/screenshots/relationships.webp)](docs/screenshots/relationships.webp)

## Try it online

| Start here | Live demo | Try this |
| --- | --- | --- |
| The meeting at Gaixia | [Volume 7, section 10](https://duliangang.github.io/shiji-atlas/?v=7&s=10) | Select a place or scroll to the next passage |
| Jiangdong | [Regions](https://duliangang.github.io/shiji-atlas/?tab=regions&region=jiangdong) | Select a red marker |
| The Chu–Han rivalry | [Xiang Yu’s network](https://duliangang.github.io/shiji-atlas/?tab=graph&person=项羽) | Select a person, then a passage |
| Events across volumes | [Timeline](https://duliangang.github.io/shiji-atlas/?tab=timeline) | Search for `206` or `鸿门` |
| People | [Index](https://duliangang.github.io/shiji-atlas/?tab=people) | Search for `韩信` (Han Xin) |

Use `J` or `↓` for the next section, `K` or `↑` for the previous one and `M` for the catalog. Drag the divider, or focus it and use the arrow keys. Press `Home` to restore the default split. Toggle 跟随定位 to pause automatic map tracking. Copy the URL to share a section, region or selected graph node.

## Run locally

With Git and Python 3 installed, run both lines in a terminal.

```sh
git clone https://github.com/duliangang/shiji-atlas.git && cd shiji-atlas
python3 -m http.server 8080 --bind 127.0.0.1
```

Open [the local reader](http://127.0.0.1:8080/). Opening the HTML file directly can prevent the browser from fetching the JSON files.

The text, indexes and SVG graph are local. The map loads from [jsrh.world](https://jsrh.world/) and requires internet access. If it fails, reading and search remain available. Select 重试 to reconnect. The [modern Chinese translation](https://jsrh.world/shiji/) is hosted separately.

## Coverage

| Collection | Included |
| --- | --- |
| Classical text | 120 volumes comprising 12 basic annals, 8 treatises, 30 hereditary houses and 70 biographies. The ten tables (volumes 13–22) are omitted. Original numbering is retained. |
| Timeline and regions | 424 reading sections and 8 regional themes. A passage can appear in multiple regions. |
| People | 88 indexed people. Name and alias matching can miss references or produce false positives. |
| Graph | 72 connections across five networks covering Chu–Han, Qin, the Warring States, the Spring and Autumn period and the reign of Emperor Wu of Han. |

Headings and reading notes are editorial. Dates are representative. Lines join selected stops and spotlights indicate approximate areas. Check primary texts and specialist maps before drawing conclusions about historical borders or exact travel routes.

## Deploy and contribute

[Report a correction](https://github.com/duliangang/shiji-atlas/issues/new/choose) · [Discussions](https://github.com/duliangang/shiji-atlas/discussions) · [Contributing](CONTRIBUTING_EN.md) · [Roadmap](ROADMAP.md)

- **GitHub Pages** — Place the project at the repository root, choose GitHub Actions under Settings → Pages → Source and push to `main` or manually start the [workflow](.github/workflows/pages.yml).
- **Self-hosting** — Serve `index.html`, `assets/` and `data/` together. Subdirectories are supported.
- **Corrections** — Include the volume, section, original phrase and supporting reference. See the [data notes](docs/DATA.md), then run `python3 scripts/build_indexes.py` and `python3 scripts/check.py`.
- **Source** — [Markup](index.html) · [Reader and map bridge](assets/app.js) · [Styles](assets/style.css) · [Index builder](scripts/build_indexes.py)

## License

The reader code and scripts use the [MIT License](LICENSE). Sima Qian wrote the classical text. See the [data notes](docs/DATA.md) for the scope of the text, editorial data and screenshots. The hosted map engine, base map data and modern translation are separate from this repository.
