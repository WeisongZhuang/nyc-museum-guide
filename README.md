<div align="center">

# 展厅领航

大都会艺术博物馆和 MoMA 的 3D 馆内导航，中英双语，手机打开就能用

[**打开网站**](https://weisongzhuang.github.io/nyc-museum-guide/) · [English site](https://weisongzhuang.github.io/nyc-museum-guide/?lang=en) · [English README](README.en.md)

作者 [Weisong Zhuang](https://github.com/WeisongZhuang)

</div>

![在大都会里连着逛 9 个厅的路线](docs/wide.jpg)

这两家博物馆很容易走丢。这个网站告诉你每个展厅里有什么，再一步步把你带过去。

| 首页 | 找画家 | 整条路线 | 逐步带路 |
| :-: | :-: | :-: | :-: |
| ![首页](docs/zh-home.jpg) | ![梵高的作品在哪](docs/zh-artist.jpg) | ![路线](docs/zh-route.jpg) | ![带路](docs/zh-step.jpg) |

## 功能

- **搜索**：画家、作品、展厅号都能搜，中英文都行，按名气排序
- **路线**：在 3D 地图上画出跨楼层的完整路线，可以只坐电梯，也可以少穿展厅
- **带路**：一步一步说明往哪走，走丢了输入墙上的展厅号就能重新规划
- **设施**：最近的厕所、出口、吃喝和存包处
- **想看清单**：把选中的作品排成一条省路的路线
- **问路卡**：一句大字英文，直接给工作人员看
- **离线可用**：打开过一次后，没有网络也能搜索和带路

收录范围：

| | 大都会第五大道馆 | MoMA |
| --- | --- | --- |
| 能走到的展厅和区域 | 370 | 103 |
| 作品条目 | 5992 | 1191 |

## 在手机上用

用浏览器打开[网站](https://weisongzhuang.github.io/nyc-museum-guide/)，右上角切换中英文。从浏览器菜单选“添加到主屏幕”，以后可以像 App 一样打开。

## 本地运行

没有后端，也不用安装依赖。

```bash
git clone https://github.com/WeisongZhuang/nyc-museum-guide.git
cd nyc-museum-guide
python3 -m http.server 8000
```

然后打开 http://localhost:8000

## 修改内容

1. 改 `src/` 里的文件
2. 运行 `python3 build.py`，重新生成 `index.html`
3. 把 `sw.js` 第二行的版本号加一，让老访客拿到新版本

| 文件 | 内容 |
| --- | --- |
| `src/template.html` | 界面、样式、3D 场景、路线计算 |
| `src/data.js` | 两馆的房间、门洞、楼梯电梯、厕所、现成路线 |
| `src/en.js` | 界面数据的英文翻译 |
| `src/zh.js` | 画家中文名和别名 |
| `works-met.json`、`works-moma.json` | 在展作品和所在展厅 |
| `s/`、`l/` | 作品小图和大图 |
| `index.html` | 由 `build.py` 生成，不要直接改 |

检查改动：

```bash
pip install playwright && playwright install chromium
python3 tests/test_site.py
```

测试会用两种语言确认每个开放展厅都走得到、只坐电梯也走得到，并检查页面没有报错。

## 工作原理

房间之间的门洞、楼梯和电梯连成一张图，用 Dijkstra 算法找最短路线，再把转弯合并成几句话。连着逛多个厅时，先走最近的一个，再用 2-opt 减少绕路。3D 画面用 [three.js](https://threejs.org/)，只在画面变化时重绘，省电。

## 数据来源和准确度

- **作品位置**来自两馆公开的藏品数据，2026 年 12 月 21–22 日版：[metmuseum/openaccess](https://github.com/metmuseum/openaccess)、[MuseumofModernArt/collection](https://github.com/MuseumofModernArt/collection)。不会自动更新，展品调整后请以现场为准。
- **房间**按官方平面图重画。大都会相邻展厅之间的门洞是推断的，MoMA 的按平面图画出。
- **开放时间**是 2026 年 12 月 24 日查的，出发前请看[大都会](https://www.metmuseum.org/plan-your-visit)和 [MoMA](https://www.moma.org/visit/) 官网。
- **步行时间**是估算，还没有在馆内实地验证。
- **中文作品名**大多是参考译名，不是馆方官方译名。
- **作品图片**都是 1917 年以前的作品，来自网上公开的图片集。

## 作者

**Weisong Zhuang** · [@WeisongZhuang](https://github.com/WeisongZhuang)

构思、需求和产品方向。代码在 Claude 协助下完成。

## 许可证

代码使用 [MIT 许可证](LICENSE)，可以自由使用和修改。作品图片和两馆的藏品数据不属于本项目，不在这个许可证范围内。three.js 也使用 MIT 许可证，见 [`lib/LICENSE.txt`](lib/LICENSE.txt)。

## 声明

这是个人项目，与大都会艺术博物馆和 MoMA 没有关系，也没有得到它们的认可。
