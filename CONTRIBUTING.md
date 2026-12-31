# 一起校读《史记》

[English](CONTRIBUTING_EN.md) · [路线图](ROADMAP.md)

## 不写代码也可以贡献

在阅读器里选中一节，复制地址栏链接，打开[勘误表单](https://github.com/duliangang/shiji-atlas/issues/new/choose)。一条反馈集中说一件事。写清原文、地图现在怎么画、你查到了什么。史料意见不同，可以把两种解释和各自的出处都列出来。

例如，读[卷七第五节](https://duliangang.github.io/shiji-atlas/?v=7&s=5)时，你会看到“项伯乃夜驰之沛公军”。地图标出了鸿门。要讨论另一处军营，可以先找出交代驻军位置的原句，再说明现代定位的依据和误差。示意路线不等于古人走过的确切道路。

想分享教案、阅读笔记，或者还拿不准某个地点，欢迎来[讨论区](https://github.com/duliangang/shiji-atlas/discussions)。请勿上传整本电子书、未获授权的译文或含个人信息的截图。

## 提交代码或数据

1. 搜索[现有问题](https://github.com/duliangang/shiji-atlas/issues)，选一件事。准备动手时可以留言，避免重复劳动。
2. Fork 仓库，从 main 建分支。在项目根目录运行 `python3 -m http.server 8080 --bind 127.0.0.1`，打开 [本地阅读器](http://127.0.0.1:8080/)。
3. 卷七对应 `data/volumes/7.json`，链接的 `s=5` 对应 `sections[4]`。地点按经度、纬度、名称排列。索引规则见 `scripts/build_indexes.py`。请从源文件修改，再生成索引，详见[数据说明](docs/DATA.md)。
4. 用 Python 3 和 Node.js 运行检查。提交源文件和相关的索引变化。

```sh
python3 scripts/build_indexes.py
python3 scripts/check.py
node --check assets/app.js
git diff --check
```

在 Pull Request 中写明改动原因和验证步骤。地理或文本修改附版本和卷页，界面修改附桌面和手机截图。地图依赖在线服务，离线也应能读原文。请只提交有权分享的内容，代码采用 MIT 许可。
