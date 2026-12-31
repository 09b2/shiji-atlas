<div align="center">

# 史记 · 舆图跟读

**读到哪一段，地图就跟到哪一年、哪一处。**

[在线演示](https://duliangang.github.io/shiji-atlas/?v=7&s=5) · [白话对照版](https://jsrh.world/shiji/7.html) · [江山入画历史地图](https://jsrh.world/) · [本地运行](#本地运行) · [English](README_EN.md)

</div>

![滚动《项羽本纪》，地图从钜鹿一路跟到广武](docs/screenshots/follow.webp)

> 韩信乃从齐往，刘贾军从寿春并行，屠城父，至垓下。
>
> —— 司马迁《史记·项羽本纪》

刘贾从寿春出发，经过城父，最后到了垓下。这三个地方离得多远？读到卷七第十节，地图会切到公元前 202 年，把三处地点连起来。点一下「城父」，就能把它移到眼前。继续往下读，下一节便是四面楚歌。

[![正文地图联动。左侧是卷七《项羽本纪》的“诸军会合”，右侧标出寿春、城父和垓下](docs/screenshots/reading.webp)](docs/screenshots/reading.webp)

**Shiji Atlas** 是一个中文古文阅读器。它把《史记》的篇章、年代、人物和地点放在同一个界面里。阅读器用原生 HTML、CSS 和 JavaScript 编写，打开本地静态服务器即可使用，无需安装前端依赖、申请密钥或配置数据库。

## 换两种读法

### 从江东出发，看看哪些故事发生在这里

在「地域」里选 **江东 · 楚吴越**，地图会照亮这片区域。点亮区内的红点，或从按时间排列的列表中选一节，就能回到原文。想看秦国如何东出，可以切到关中，再对照中原。

[![江东聚光灯。左侧选择历史地域与篇章，右侧地图照亮江东并标出事件地点](docs/screenshots/jiangdong.webp)](docs/screenshots/jiangdong.webp)

### 从项羽出发，沿着人物关系读下去

打开「关系图」，点项羽，再点范增或刘邦。图中的连线会随之变化，详情栏列出人物关系和相关篇章。选一篇回到正文，就能换一个人的视角看楚汉之争。

[![楚汉争霸人物关系图。项羽居中，周围显示刘邦、范增、韩信等人物，右侧列出关系和原文入口](docs/screenshots/relationships.webp)](docs/screenshots/relationships.webp)

## 在线体验

| 想从哪里开始 | 在线体验 | 操作 |
| --- | --- | --- |
| 垓下会师 | [卷七 · 第十节](https://duliangang.github.io/shiji-atlas/?v=7&s=10) | 点击地名，或滚动原文跟随定位 |
| 江东 | [地域聚光](https://duliangang.github.io/shiji-atlas/?tab=regions&region=jiangdong) | 点红点进入相关章节 |
| 楚汉争霸 | [项羽的关系图](https://duliangang.github.io/shiji-atlas/?tab=graph&person=项羽) | 点人物换焦点，点篇章回到地图 |
| 同一年发生的事 | [时间轴](https://duliangang.github.io/shiji-atlas/?tab=timeline) | 搜索 `206` 或 `鸿门` |
| 同一人的不同记载 | [人物索引](https://duliangang.github.io/shiji-atlas/?tab=people) | 搜索 `韩信`，查看跨卷线索 |

**阅读操作**　按 `J` / `↓` 读下一节，`K` / `↑` 读上一节，`M` 打开目录。桌面端可拖动中间分隔条，也可聚焦后按左右键调整，按 `Home` 复位。关闭「跟随定位」可以固定地图读长段落。复制地址栏链接可分享当前章节、选中地域或关系图人物。

## 本地运行

安装 Git 和 Python 3 后，在终端运行下面两行命令。

```sh
git clone https://github.com/duliangang/shiji-atlas.git && cd shiji-atlas
python3 -m http.server 8080 --bind 127.0.0.1
```

打开 [本地阅读器](http://127.0.0.1:8080/)。页面使用 `fetch` 加载 JSON，直接双击 HTML 文件可能无法读取数据。

**联网范围**　古文、索引和人物关系图随仓库提供。动态底图由 [江山入画](https://jsrh.world/) 的在线页面加载，需要联网。地图连接失败时仍可阅读、检索和查看人物关系，恢复网络后点击「重试」。[白话对照版](https://jsrh.world/shiji/) 单独提供。

## 收录范围与读图提示

| 内容 | 当前版本 |
| --- | --- |
| 古文 | 120 卷，含十二本纪、八书、三十世家、七十列传。保留原卷号，未收录十表（卷十三至二十二） |
| 时间与地域 | 424 个阅读节次，8 个地域主题。同一节可关联多个地域 |
| 人物 | 88 位人物的姓名、别名与篇章索引。关键词匹配可能误收或遗漏 |
| 关系图 | 72 条关系，分楚汉争霸、大秦帝国、战国纵横、春秋孔门、汉武盛世五组 |

章节标题与导读是编辑辅助。地图采用代表年份，年代未定的段落会标注「上古地望」。路线依次连接选定地点，聚光圈表示大致范围。地名、边界与连线适合辅助阅读，考证时请核对原文和专业地图。

## 部署与贡献

读到一处地名有疑问？[提交勘误](https://github.com/duliangang/shiji-atlas/issues/new/choose)，附上卷名、原句和依据即可。也欢迎在[讨论区](https://github.com/duliangang/shiji-atlas/discussions)分享课堂用法。

[首次贡献](CONTRIBUTING.md) · [适合新手的任务](https://github.com/duliangang/shiji-atlas/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) · [路线图](ROADMAP.md)

- **GitHub Pages**　将项目目录的内容放在仓库根目录，在 Settings → Pages → Source 选择 GitHub Actions。推送到 `main` 或手动运行 [部署工作流](.github/workflows/pages.yml)。
- **自托管**　将 `index.html`、`assets/`、`data/` 放在同一静态目录。支持部署在子路径。
- **修改数据**　从 [数据说明](docs/DATA.md) 开始。改完运行 `python3 scripts/build_indexes.py` 和 `python3 scripts/check.py`。提交勘误时请附卷名、节名、原句与依据。
- **开发入口**　[页面结构](index.html) · [阅读与地图联动](assets/app.js) · [样式](assets/style.css) · [索引生成器](scripts/build_indexes.py)

## 许可

阅读器代码与脚本使用 [MIT 许可证](LICENSE)。古文作者为司马迁。整理文本、编辑数据、截图与在线地图的范围见[数据说明](docs/DATA.md)。本仓库不包含江山入画地图引擎、底图数据或白话译文。
