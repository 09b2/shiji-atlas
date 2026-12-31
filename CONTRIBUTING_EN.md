# Contributing to Shiji Atlas

[中文](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)

## Report a correction without writing code

Copy the URL of the passage and [open an issue](https://github.com/duliangang/shiji-atlas/issues/new/choose). English is welcome. Include a short quotation, what you see, your proposed correction, and an edition, page or source link. Describe uncertainty when scholars disagree.

For example, [volume 7, section 5](https://duliangang.github.io/shiji-atlas/?v=7&s=5) describes Xiang Bo riding to Liu Bang’s camp. The map marks Hongmen. To propose a second marker, distinguish evidence for the ancient camp name from evidence for its modern location. Connecting lines are schematic.

Share teaching ideas and open questions in [Discussions](https://github.com/duliangang/shiji-atlas/discussions). Keep personal information, complete ebooks and unauthorized translations out of public submissions.

## Submit a patch

1. [Check existing issues](https://github.com/duliangang/shiji-atlas/issues), fork the repository and branch from main.
2. Run `python3 -m http.server 8080 --bind 127.0.0.1` in the project root and visit [the local reader](http://127.0.0.1:8080/).
3. In `data/volumes/7.json`, section 5 is `sections[4]`. Stops use longitude, latitude and name. Edit source data or the rules in `scripts/build_indexes.py`, then regenerate the index. See [data notes](docs/DATA.md).
4. Run the checks with Python 3 and Node.js and commit any relevant index changes.

```sh
python3 scripts/build_indexes.py
python3 scripts/check.py
node --check assets/app.js
git diff --check
```

Explain your change and how you tested it. Cite sources for data changes. Add desktop and mobile screenshots for interface changes. Test reading with the online map unavailable. Only contribute material you have permission to share. Code is licensed under MIT.
