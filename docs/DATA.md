# 数据与地图联动 · Data and map integration

## 文件与编号 · Files and numbering

| 文件 / File | 内容 / Contents |
| --- | --- |
| `data/catalog.json` | 卷号、篇名、分类、节数、字数与首年 / Volume metadata |
| `data/volumes/{v}.json` | 每卷的原文段落、导读、年代和路线 / Text, reading notes, years and stops |
| `scripts/build_indexes.py` | 人物别名、关系与地域规则 / Aliases, relationships and region rules |
| `data/indexes.json` | 自动生成的四组索引 / Generated timeline, regions, people and relations |

- URL 中 `?v=7&s=10` 表示卷七第十节，对应 `data/volumes/7.json` 的 `sections[9]`。正文卷号从 1 到 130，跳过 13–22。索引中的 `s` 从 0 开始。
- URLs use one-based section numbers. In JSON, `s` is a zero-based index into `sections`. Volume IDs retain their original numbering.
- `year: 202` 表示前 202 年，地图请求换算为 `-202`。零表示未指定年份，使用前 206 年底图辅助定位。路线点依次是经度、纬度、显示名称。
- Positive years in the data represent BCE dates. Zero means undated, with a 206 BCE reference map. Each route stop is `[longitude, latitude, label]`.
- 地域索引优先匹配路线地名，再按首个坐标粗分。人物索引匹配卷名、节名、导读与原文中的别名。关系为人工整理的阅读线索。地图仅显示区域内部分点位，邻近标记会合并显示。
- Regional tags use place names with coordinate fallback. People are matched against volume titles, headings, notes and passages. Graph edges are editorial. The spotlight shows a subset of points to reduce overlap.

## 运行与复核 · Rebuild and verify

在项目根目录运行 / From the project root

```sh
python3 scripts/build_indexes.py
python3 scripts/check.py
```

## 地图通信 · Map bridge

阅读器用 iframe 加载 `https://jsrh.world/?year=-202&presentation=1`。收到 `atlas:ready` 后发送 `atlas:present`，参数为请求编号、年份与镜头。地图返回 `atlas:projection`，供阅读器在 SVG 上定位。只接受指定来源和窗口的消息。服务不可用时，原文和索引仍从本地提供。

The embedded frame loads an external service. Requests expose normal network metadata to that service. The reader sends the year and camera via `postMessage`. It validates the origin, source window and request ID. The projection is relative to 110° E, 34° N. The reader draws the SVG overlay locally and waits for `atlas:done` before sending the next view.

## 来源与许可范围 · Provenance and scope

古文署名西汉司马迁，来自江山入画整理的《史记》阅读数据。节名、导读、地点选取和关系标注属于现代整理内容。本项目未附现代译注、电子书文件或地图数据。现有卷文件没有逐卷底本版本记录。引用时请核对所用版本。MIT 许可针对阅读器和脚本，不代表对第三方整理成果、地图服务或截图中的底图另行授权。

The text comes from Jiangshan Ruhua’s reading dataset for Sima Qian’s *Shiji*. Individual JSON files do not specify a source edition. Headings, introductions, selected coordinates and relationship labels are modern editorial material. Verify the edition when citing. The code license does not confer rights to third-party editorial material, the hosted service or the cartography visible in the screenshots.

## 在线演示的来源标记 · Demo attribution

官方 GitHub Pages 演示向 jsrh.world 请求嵌入地图或打开主站时，链接携带固定的 `utm_source=shiji_atlas`。服务端用访问日志估算演示加载和后续访问。该参数不含个人标识，本地运行和其他部署不添加此参数。

The official GitHub Pages demo adds a constant source label to map and reader requests to jsrh.world. Server logs help estimate embedded loads and subsequent visits. The label contains no user identifier. Local and self-hosted copies omit it.
