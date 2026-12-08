# GitHub 个人主页自定义完全指南

> 整理日期：2026-12-08
> 范围：个人账号主页 `github.com/<username>` 的 Profile README、资料设置、Markdown/HTML 能力边界，以及徽章、统计卡片、动态内容等第三方生态。
> 来源原则：优先使用 GitHub 官方文档、GitHub Blog、GFM 规范与各工具官方仓库；来自社区实践的细节会单独标注。

\---

## 目录

1. Profile README：机制与创建
2. 个人资料设置（非 README）
3. Markdown 与 HTML 能力边界
4. 徽章：shields.io
5. 统计卡片与技能展示
6. 动态内容与自动更新
7. 模板、生成器与资源
8. 最佳实践与常见坑
9. 参考链接汇总

\---

## 1\. Profile README：机制与创建

### 1.1 它是什么

Profile README 是显示在个人主页 `github.com/<username>` 顶部的 Markdown 内容，位于简介（bio）与置顶仓库（Pinned repositories）之间。实现方式是一个"特殊仓库"：**仓库名与用户名完全相同**，其根目录的 `README.md` 会被 GitHub 渲染到个人主页上。

官方文档：[Managing your profile README](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)

### 1.2 生效条件（四条缺一不可）

GitHub 官方文档列出四个条件：

1. 存在一个仓库，名称与你的 GitHub 用户名**完全一致**（例如用户名 `octocat`，仓库名就是 `octocat`）；
2. 该仓库是 **Public**；
3. 仓库**根目录**包含 `README.md`；
4. `README.md` 内容非空。

补充规则：

* Profile README 不适用于 **managed user accounts**（企业托管用户账号）。
* 如果你的同名公开仓库创建于 **2020 年 7 月** 之前，README 不会被自动展示，需要在仓库页面点击 **Share to profile**。
* 仓库删除、README 被删除或清空、仓库转为私有、仓库改名不再匹配用户名时，主页上的 README 会消失。

### 1.3 创建步骤

**网页端：**

1. 打开 [https://github.com/new](https://github.com/new)；
2. Repository name 填你的 GitHub 用户名——GitHub 会提示 *"You found a secret! `<user>/<user>` is a ✨ special ✨ repository..."*；
3. 可见性选择 **Public**；
4. 勾选 **Add a README file**；
5. 点击 **Create repository**；
6. 在仓库中点击 README 的编辑按钮，写入内容后提交。

**本地 git：**

```bash
git clone git@github.com:<username>/<username>.git
cd <username>
# 编辑 README.md
git add README.md
git commit -m "Update profile README"
git push
```

> 注意：README 必须位于仓库的\*\*默认分支\*\*（`main` 或 `master`），否则个人主页不会渲染它。

### 1.4 显示位置

* 个人主页顶部（bio 下方、Pinned repositories 上方）；
* 同一个 `README.md` 也会正常显示在该特殊仓库的仓库页上。

### 1.5 组织主页的 Profile README

组织主页的机制与个人不同：

|类型|位置|可见性|
|-|-|-|
|公开组织 README|`<org>/.github/profile/README.md`（仓库必须 public）|所有人|
|成员专用 README|`<org>/.github-private/profile/README.md`（仓库 private）|仅组织成员|

* 组织主页**根目录**的 `README.md` 不会显示，必须是 `profile/README.md`。
* 组织主页最多可置顶 **6 个公开仓库 + 6 个成员可见仓库**。
* 官方文档：[Customizing your organization's profile](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile)

### 1.6 常见坑

* 仓库名拼写/大小写与用户名不一致（建议逐字符核对）；
* 仓库是 Private；
* README 不在根目录，或文件名不是 `README.md`；
* README 在非默认分支；
* 从别处 fork 来的同名仓库不生效——必须是你自己账号下的仓库；
* 组织主页把内容放到了 `.github/README.md` 而不是 `.github/profile/README.md`。

\---

## 2\. 个人资料设置（非 README）

Profile README 之外，主页上还有一整圈可配置的资料项。官方教程：[Personalize your profile](https://docs.github.com/en/account-and-profile/tutorials/personalize-your-profile)

|项目|说明|限制 / 入口|
|-|-|-|
|头像|Settings → Public profile → Profile picture；支持 JPEG/PNG/GIF|文件 < 1 MB，尺寸 < 3000×3000 px，官方推荐约 500×500|
|姓名|显示名称，可与 username 不同|—|
|Bio|一句话自我介绍，支持 emoji 和 @组织|**160 字符**|
|Pronouns|代词字段|仅对已登录用户可见|
|Status|状态消息 + emoji，可设 Busy、过期时间、可见范围|可随时清除|
|Social links|社交账号链接|**最多 4 个**，需填写完整 URL|
|Website|个人网站 / 博客|1 个|
|Location / time zone|所在地与时区|—|
|Pinned items|置顶仓库或 Gist，可拖拽排序|**最多 6 个**；未设置时显示自动选取的 Popular repositories|
|Achievements|成就徽章（如 Pull Shark、Starstruck 等）|达成条件后自动获得，无需配置|
|Profile visibility|私密资料模式|头像、bio、README 等公开内容仍可见；代词等部分字段隐藏|

建议优先级：**头像 → bio（写清"我是谁 + 做什么 + 技术方向"）→ 4 个社交链接 → 6 个置顶仓库**，这比堆砌 README 徽章更能提升第一印象。

\---

## 3\. Markdown 与 HTML 能力边界

### 3.1 GFM 支持什么

GitHub 使用 **GitHub Flavored Markdown（GFM）**，它是 CommonMark 的严格超集，额外提供 5 个扩展：

|扩展|语法|说明|
|-|-|-|
|表格|`\| a \| b \|` + `---` 分隔行|支持 `:---` / `:---:` / `---:` 对齐|
|任务列表|`- \[ ]` / `- \[x]`|渲染为复选框|
|删除线|`\~\~text\~\~`|渲染为 `<del>`|
|扩展自动链接|裸 `https://...`、`www.`、邮箱|无需 `<>` 自动成链|
|Tagfilter|—|安全过滤危险 HTML 标签|

CommonMark 的基础语法（标题、列表、引用、代码块、链接、图片、分隔线、强调等）全部可用。官方规范：[https://github.github.com/gfm/](https://github.github.com/gfm/)

### 3.2 HTML 会被怎样处理

GitHub 先用 [github/markup](https://github.com/github/markup) 渲染 README，再通过 [html-pipeline](https://github.com/github/html-pipeline) 做白名单清洗：

* 不在白名单中的标签会被**移除**；
* 白名单标签上的非白名单属性会被**剥离**；
* `<script>`、事件处理器（如 `onclick`）、内联 `style`、`class`、`id` 会被过滤；
* `a` 的 `href` 仅允许 `http://`、`https://`、`mailto:` 和相对路径；
* `img` 的 `src` 仅允许 `http://`、`https://` 和相对路径。

实际广泛可用、且被 GitHub 官方示例使用的标签包括：

* 布局：`<p align="center">`、`<div align="center">`、`<br>`
* 图片：`<img>`、`<picture>`、`<source>`
* 折叠：`<details>`、`<summary>`
* 文本：`<b>`、`<strong>`、`<i>`、`<em>`、`<code>`、`<kbd>`、`<sub>`、`<sup>`、`<del>`
* 表格：`<table>`、`<thead>`、`<tbody>`、`<tr>`、`<td>`、`<th>`
* 标题：`<h1>` 到 `<h6>`

> 说明：github/markup 的公开列表是旧版文档，线上实际白名单更宽（例如 `<details>`、`<picture>` 并不在旧列表中，但可正常使用）。最终以 GitHub 页面的实际渲染为准，编辑时用 Preview 验证。

### 3.3 常用布局技巧

**居中头像 / 标题：**

```html
<p align="center">
  <img src="./assets/avatar.png" width="120" alt="avatar" />
</p>

<h1 align="center">Hi, I'm Your Name 👋</h1>
```

**折叠内容（避免 README 过长）：**

```html
<details>
  <summary>📫 联系方式（点击展开）</summary>

  - Email: you@example.com
  - Blog: https://example.com
  - LinkedIn: https://linkedin.com/in/...
</details>
```

**一行居中徽章：**

```html
<p align="center">
  <img src="https://img.shields.io/badge/-Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/-TypeScript-3178C6?style=for-the-badge\&logo=typescript\&logoColor=white" alt="TypeScript" />
</p>
```

### 3.4 相对路径与图片

* 相对路径会按照 **README 所在仓库的默认分支**解析。因此 profile 仓库里的 `./assets/x.png` 通常可以正常显示（社区验证）。
* 更稳妥的写法是绝对 raw URL：
`https://raw.githubusercontent.com/<user>/<repo>/<branch>/path/to/image.png`
* 组织主页 README 位于 `.github/profile/` 子目录，相对路径可能被错误解析，建议直接用 raw 绝对 URL。
* 图片缓存由 GitHub 的 Camo 图片代理处理，更新仓库图片后主页可能不会立即变化。

### 3.5 深色 / 浅色自适应

GitHub 官方博客推荐使用 `<picture>` + `prefers-color-scheme`：

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="light.svg">
  <img alt="说明文字" src="fallback.svg">
</picture>
```

统计卡片也可以按深浅主题切换不同 URL：

```html
<picture>
  <source media="(prefers-color-scheme: dark)"
          srcset="https://github-readme-stats.vercel.app/api?username=USER\&theme=tokyonight\&hide\_border=true">
  <source media="(prefers-color-scheme: light)"
          srcset="https://github-readme-stats.vercel.app/api?username=USER\&theme=default\&hide\_border=true">
  <img alt="GitHub Stats"
       src="https://github-readme-stats.vercel.app/api?username=USER\&theme=default\&hide\_border=true">
</picture>
```

* 旧的 `#gh-dark-mode-only` / `#gh-light-mode-only` 片段是遗留方案，优先使用 `<picture>`。
* 参考：[GitHub Blog：How to make your images in Markdown on GitHub adjust for dark mode and light mode](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/)

\---

## 4\. 徽章：shields.io

shields.io 是最常用的徽章服务，输出 SVG 图片，任何支持 Markdown 图片的地方都能用。

### 4.1 静态徽章

URL 格式：

```text
https://img.shields.io/badge/<LABEL>-<MESSAGE>-<COLOR>
```

示例：

```md
!\[Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
!\[VS Code](https://img.shields.io/badge/VS\_Code-007ACC?style=flat-square\&logo=visualstudiocode\&logoColor=white)
```

路径编码规则：

* 单个 `\_` 表示空格；
* 双下划线 `\_\_` 表示字面下划线；
* `--` 表示字面连字符；
* 特殊字符需要 URL 编码（如空格 `%20`、颜色中的 `#` 写成 `%23`）。

颜色写法：命名色（`brightgreen`、`green`、`blue`、`red`、`lightgrey` 等）、Hex、RGB、HSL、CSS 命名色；也支持语义别名 `success`、`important`、`critical`、`informational`、`inactive`。

### 4.2 常用查询参数

|参数|作用|示例|
|-|-|-|
|`style`|徽章样式|`flat`（默认）、`flat-square`、`plastic`、`for-the-badge`、`social`|
|`logo`|Simple Icons 图标 slug|`logo=python`|
|`logoColor`|图标颜色|`logoColor=white`|
|`label`|覆盖左侧标签文字|`label=build`|
|`labelColor` / `color`|左右两侧颜色|`color=blue`|
|`cacheSeconds`|缓存秒数|`cacheSeconds=3600`|
|`link`|让整张徽章可点击|`link=https://example.com`|

图标 slug 查询：[https://simpleicons.org/](https://simpleicons.org/)

### 4.3 动态徽章

**Dynamic JSON Badge**：从任意 JSON 接口取值。

```text
https://img.shields.io/badge/dynamic/json?url=<JSON\_URL>\&query=<JSONPath>\&label=<LABEL>\&color=<COLOR>
```

示例（读取 `package.json` 中的版本号）：

```text
https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fuser%2Frepo%2Fmain%2Fpackage.json\&query=$.version\&label=version\&color=blue
```

**Endpoint Badge**：自己提供一个返回 shields 约定格式的接口：

```json
{
  "schemaVersion": 1,
  "label": "hello",
  "message": "sweet",
  "color": "green"
}
```

然后用 `https://img.shields.io/endpoint?url=<你的接口地址>` 引用。适合自建动态数据（最新文章、项目状态等）。

官方文档：[Static badges](https://shields.io/badges) · [Dynamic JSON Badge](https://shields.io/badges/dynamic-json-badge) · [Endpoint Badge](https://shields.io/badges/endpoint-badge)

> shields.io 本身是开源项目（\[badges/shields](https://github.com/badges/shields)），公共实例不可用时可以自托管。

\---

## 5\. 统计卡片与技能展示

这一节列出的服务本质上都是**第三方服务器实时渲染的 SVG 图片**，嵌入方式就是 Markdown 图片语法。它们的共同风险是：服务挂掉、限流、域名迁移、主题与 GitHub 深浅色不匹配。

### 5.1 github-readme-stats

仓库：[https://github.com/anuraghazra/github-readme-stats](https://github.com/anuraghazra/github-readme-stats)

**GitHub 统计卡：**

```md
\[!\[GitHub Stats](https://github-readme-stats.vercel.app/api?username=YOUR\_NAME\&show\_icons=true\&theme=tokyonight\&hide\_border=true\&count\_private=true)](https://github.com/anuraghazra/github-readme-stats)
```

**常用语言卡：**

```md
\[!\[Top Langs](https://github-readme-stats.vercel.app/api/top-langs/?username=YOUR\_NAME\&layout=compact\&theme=tokyonight\&hide\_border=true)](https://github.com/anuraghazra/github-readme-stats)
```

**WakaTime 卡：**

```md
!\[WakaTime](https://github-readme-stats.vercel.app/api/wakatime?username=YOUR\_NAME\&layout=compact\&display\_format=percent)
```

常用参数：

* 通用：`theme`、`hide\_border`、`border\_radius`、`bg\_color`、`title\_color`、`text\_color`、`icon\_color`、`locale`、`custom\_title`、`cache\_seconds`
* 统计卡：`show\_icons`、`hide`、`hide\_title`、`hide\_rank`、`include\_all\_commits`、`count\_private`、`commits\_year`
* 语言卡：`layout`（`compact` 等）、`hide`、`hide\_langs\_below`、`card\_width`
* WakaTime：需在 WakaTime 设置中公开统计；支持 `layout`、`display\_format`、`langs\_count`、`hide\_progress` 等

注意事项：

* 公共 Vercel 实例是 **best-effort**，高峰期可能变慢或失败；重要场景建议自托管。
* 官方 README 提示项目维护状态有限，可关注替代方案或自托管部署。
* `count\_private=true` 需要服务端能读取私有贡献数据，公共实例的统计口径以其说明为准。

### 5.2 github-readme-streak-stats

仓库：[https://github.com/DenverCoder1/github-readme-streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats)

```md
\[!\[GitHub Streak](https://streak-stats.demolab.com/?user=YOUR\_NAME\&theme=tokyonight\&hide\_border=true)](https://github.com/DenverCoder1/github-readme-streak-stats)
```

* 展示：总贡献数、当前连续天数、最长连续天数。
* 常用参数：`user`（必填）、`theme`、`hide\_border`、`background`、`border`、`stroke`、`ring`、`fire`、`currStreakNum`、`sideNums`、`currStreakLabel`、`sideLabels`、`dates`、`date\_format`、`locale`、`short\_numbers`、`type`、`mode`、`exclude\_days`、`disable\_animations`。
* 注意：旧域名 `github-readme-streak-stats.herokuapp.com` 已废弃，当前官方域名是 `streak-stats.demolab.com`。

### 5.3 github-profile-trophy

仓库：[https://github.com/ryo-ma/github-profile-trophy](https://github.com/ryo-ma/github-profile-trophy)

```md
\[!\[Trophy](https://github-profile-trophy.vercel.app/?username=YOUR\_NAME\&theme=onedark\&column=7\&margin-w=15\&margin-h=15)](https://github.com/ryo-ma/github-profile-trophy)
```

* 参数：`title`、`rank`、`column`（默认 6）、`row`（默认 3）、`theme`、`margin-w`、`margin-h`、`no-bg`、`no-frame`。
* 奖杯等级：`SECRET`、`SSS`、`SS`、`S`、`AAA`、`AA`、`A`、`B`、`C`、`UNKNOWN`。
* `title` 与 `rank` 支持 `-` 前缀排除，例如 `title=-Stars,-Followers`。
* `column=-1` 表示按奖杯数量自适应宽度（此时 `row` 被忽略）。

### 5.4 github-readme-activity-graph

仓库：[https://github.com/Ashutosh00710/github-readme-activity-graph](https://github.com/Ashutosh00710/github-readme-activity-graph)

```md
\[!\[Activity Graph](https://github-readme-activity-graph.vercel.app/graph?username=YOUR\_NAME\&theme=dracula\&area=true\&hide\_border=true)](https://github.com/Ashutosh00710/github-readme-activity-graph)
```

* 参数：`theme`、`bg\_color`、`color`、`title\_color`、`line`、`point`、`area`、`area\_color`、`hide\_border`、`hide\_title`、`custom\_title`、`radius`、`height`、`days`（1–90）、`from` / `to`、`grid`。
* 适合展示最近一段时间的贡献活跃度，比单张统计卡更有"动态感"。

### 5.5 lowlighter/metrics

仓库：[https://github.com/lowlighter/metrics](https://github.com/lowlighter/metrics)

功能最全的方案：通过 GitHub Action 定时生成 SVG 并提交回仓库，支持几十个插件（语言、日历、习惯、成就、话题等）。

```yaml
name: Metrics
on:
  schedule: \[{cron: "0 0 \* \* \*"}]
  workflow\_dispatch:
  push: {branches: \["main"]}
jobs:
  github-metrics:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: lowlighter/metrics@latest
        with:
          token: ${{ secrets.METRICS\_TOKEN }}
          base: header, activity, community, repositories, metadata
          plugin\_languages: yes
          plugin\_isocalendar: yes
          plugin\_habits: yes
```

嵌入：

```md
!\[Metrics](https://raw.githubusercontent.com/YOUR\_NAME/YOUR\_NAME/main/github-metrics.svg)
```

要点：

* 需要在仓库 Secrets 中配置 `METRICS\_TOKEN`（建议 classic PAT，按需最小权限）。
* Action 需要 `permissions: contents: write` 才能把 SVG 提交回仓库。
* 可视化配置器：[https://metrics.lecoq.io](https://metrics.lecoq.io)（公共实例有缓存与限流，部分插件可能不可用）。

### 5.6 github-profile-summary-cards

仓库：[https://github.com/vn7n24fzkq/github-profile-summary-cards](https://github.com/vn7n24fzkq/github-profile-summary-cards)

直接用图片 URL：

```md
!\[Profile Details](https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=YOUR\_NAME\&theme=github\_dark)
!\[Top Language](https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=YOUR\_NAME\&theme=github\_dark)
```

可用卡片：`profile-details`、`repos-per-language`、`most-commit-language`、`stats`、`productive-time`。

也提供 Action 版本：把生成的 SVG 提交到 `profile-summary-card-output/<theme>/`，README 引用仓库内的文件，减少对公共实例的依赖。

### 5.7 skillicons.dev（技术栈图标）

仓库：[https://github.com/tandpfun/skill-icons](https://github.com/tandpfun/skill-icons)

```md
\[!\[My Skills](https://skillicons.dev/icons?i=js,ts,react,python,docker,git\&theme=dark\&perline=8)](https://skillicons.dev)
```

* `i`：逗号分隔的图标 ID，`i=all` 显示全部；
* `theme`：`dark`（默认）/ `light`；
* `perline`：每行图标数，1–50，默认 15；
* 居中可包一层 `<p align="center">`。

### 5.8 选择建议

|需求|推荐|
|-|-|
|轻量统计|github-readme-stats 统计卡 + top-langs|
|连续打卡感|streak-stats|
|活跃度曲线|activity-graph|
|奖杯/成就感|github-profile-trophy|
|一张图全都要|lowlighter/metrics|
|语言占比|top-langs 或 summary-cards|
|技术栈展示|skillicons.dev|

**原则：2–3 张卡片足够。** 卡片越多，第三方服务同时挂掉/变慢的概率越大，页面也越拥挤。

\---

## 6\. 动态内容与自动更新

### 6.1 GitHub Actions 定时更新模式

绝大多数"自动更新 README"的方案都遵循同一模式：

```yaml
name: Update README
on:
  schedule:
    - cron: "0 0 \* \* \*"   # UTC 时间，每天 0 点
  workflow\_dispatch:

permissions:
  contents: write

jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Update content
        run: |
          # 运行脚本，修改 README.md
          python scripts/update\_readme.py

      - name: Commit and push
        run: |
          git config user.name "github-actions\[bot]"
          git config user.email "41898282+github-actions\[bot]@users.noreply.github.com"
          git add README.md
          git diff --cached --quiet || git commit -m "chore: update README"
          git push
```

官方规则（[Events that trigger workflows – schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)）：

* cron 使用 **UTC**，5 字段 POSIX 语法；
* 最短调度间隔为 **5 分钟**；
* 定时工作流只在**默认分支**的最新提交上运行；
* 公开仓库连续 **60 天无活动**会自动禁用 scheduled workflows；
* fork 的仓库默认不运行定时工作流；
* 需要仓库 Actions 设置允许写权限，或 workflow 中声明 `permissions: contents: write`。

### 6.2 贡献贪吃蛇（Platane/snk）

仓库：[https://github.com/Platane/snk](https://github.com/Platane/snk)

```yaml
name: generate snake
on:
  schedule:
    - cron: "0 0 \* \* \*"
  workflow\_dispatch:

jobs:
  generate:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: Platane/snk@v3
        with:
          github\_user\_name: ${{ github.repository\_owner }}
          outputs: |
            dist/github-snake.svg
            dist/github-snake-dark.svg?palette=github-dark

      - uses: crazy-max/ghaction-github-pages@v4
        with:
          target\_branch: output
          build\_dir: dist
        env:
          GITHUB\_TOKEN: ${{ secrets.GITHUB\_TOKEN }}
```

README 中引用（带深浅色适配）：

```html
<picture>
  <source media="(prefers-color-scheme: dark)"
          srcset="https://raw.githubusercontent.com/USER/USER/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)"
          srcset="https://raw.githubusercontent.com/USER/USER/output/github-snake.svg">
  <img alt="github contribution snake"
       src="https://raw.githubusercontent.com/USER/USER/output/github-snake.svg">
</picture>
```

要点：

* `outputs` 中可用查询参数控制配色：`palette=github-dark`、`color\_snake`、`color\_dots`（5 个颜色，逗号分隔）、`color\_background`（仅 GIF）。
* 只需要 SVG 时可用 `Platane/snk/svg-only@v3`。
* 生成分支（这里是 `output`）与源码分支分开，避免互相触发循环。

### 6.3 打字机效果（readme-typing-svg）

仓库：[https://github.com/DenverCoder1/readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg)

```md
\[!\[Typing SVG](https://readme-typing-svg.demolab.com/?lines=First+line+of+text;Second+line+of+text)](https://git.io/typing-svg)
```

完整示例：

```md
<img src="https://readme-typing-svg.demolab.com/?lines=Hello+World!;I+love+open+source;\&font=Fira%20Code\&center=true\&width=380\&height=50\&duration=4000\&pause=1000\&color=36BCF7" alt="Typing SVG">
```

* `lines`：分号分隔每行文本，空格用 `+` 或 `%20`；
* `font`：Google Fonts 字体名（默认 `monospace`）；
* `color`：十六进制颜色，**不带 `#`**；
* `center`、`vCenter`、`multiline`、`duration`、`pause`、`repeat`、`size`、`width`、`height` 等参数可调。
* 旧域名 `readme-typing-svg.herokuapp.com` 已废弃，使用 `readme-typing-svg.demolab.com`。

### 6.4 访问量徽章

仓库：[https://github.com/antonkomarev/github-profile-views-counter](https://github.com/antonkomarev/github-profile-views-counter)

```md
!\[](https://komarev.com/ghpvc/?username=YOUR\_NAME\&style=for-the-badge\&color=blueviolet\&label=PROFILE+VIEWS)
```

参数：`color`、`style`、`label`、`base`（起始值）、`abbreviated`（显示 `12.3K`）。

注意：它统计的是**图片请求次数**，不是独立访客——每次刷新都会 +1，包括你自己的访问；GitHub 的 Camo 图片代理会隐藏访客 IP/UA，因此无法做去重。

### 6.5 Spotify 正在播放卡片

仓库：[https://github.com/kittinan/spotify-github-profile](https://github.com/kittinan/spotify-github-profile)

旧域名 `spotify-github-profile.vercel.app` 已更换，当前使用 `spotify-github-profile.kittinanx.com`。

推荐流程：在仓库页面点击 **Connect with Spotify** 授权 → 在生成页面选择主题/颜色 → 复制生成的图片 URL 放入 README。

```md
\[!\[Spotify](https://spotify-github-profile.kittinanx.com/api/view?uid=YOUR\_UID\&cover\_image=true\&theme=default\&border\_radius=15\&bar\_color=53b14f)](https://github.com/kittinan/spotify-github-profile)
```

参数：`theme`、`background\_color`、`border\_radius`、`bar\_color`、`cover\_image`、`show\_offline`、`interchange`、`mode` 等。需要自托管时可参考仓库的环境变量与 Vercel/本地部署说明。

### 6.6 WakaTime 统计

两种方式：

1. **github-readme-stats 的 WakaTime 卡**（见 5.1）：需要在 WakaTime 设置中公开代码时长与语言统计。
2. **waka-readme-stats Action**：定时把编程数据写进 README 的标记区间，例如：

```md
   <!--START\_SECTION:waka-->
   <!--END\_SECTION:waka-->
   ```

   Action 需要仓库 Secrets 中配置 `WAKATIME\_API\_KEY`（可选 `GH\_TOKEN`），支持语言、编辑器、总时长、时区等开关。

### 6.7 自动更新博客 / 最近动态

通用做法：

1. 在 README 中放一对注释标记：

```md
   <!--START\_SECTION:blog-->
   <!--END\_SECTION:blog-->
   ```

2. 写脚本（RSS、GitHub API、Dev.to API 等）抓取最新内容；
3. GitHub Actions 定时运行脚本，用正则替换两个标记之间的内容并提交。

这类"标记 + 定时脚本"模式的好处是：README 的其余部分仍然可以手工编辑，不会被自动生成内容覆盖。

\---

## 7\. 模板、生成器与资源

### 7.1 Awesome 列表

* **abhisheknaiidu/awesome-github-profile-readme** — [https://github.com/abhisheknaiidu/awesome-github-profile-readme](https://github.com/abhisheknaiidu/awesome-github-profile-readme)
最知名的 Profile README 合集，分类包括：GitHub Actions、Game Mode、Code Mode、Dynamic Realtime、A Little Bit of Everything、Descriptive、Simple but Innovative、Typing Mode、Anime、Minimalistic、GIFs、Just Images、Badges、Icons、Retro 等，另有 Tools 与教程区。
* **elangosundar/awesome-README-templates** — [https://github.com/elangosundar/awesome-README-templates](https://github.com/elangosundar/awesome-README-templates)
更偏"模板"的合集，按 Art、Code Styled、Creativity、Dynamic Realtime、Minimal、Tabular 等分类。

### 7.2 生成器

* **rahuldkjain/github-profile-readme-generator** — [https://github.com/rahuldkjain/github-profile-readme-generator](https://github.com/rahuldkjain/github-profile-readme-generator)
在线填表生成 Markdown 的生成器，支持头像、简介、技术栈图标、社交链接、访客计数器、GitHub 统计卡、Top Skills、Streak Stats、Dev.to/Medium/RSS 博客文章等。
在线版：[https://rahuldkjain.github.io/gh-profile-readme-generator/](https://rahuldkjain.github.io/gh-profile-readme-generator/)

使用建议：先用生成器产出**第一版可用的 README**，再手工删减、统一主题、补充个人内容。生成器的默认模板通常元素过多。

### 7.3 经典结构

一个信息密度合理、不过度堆砌的结构：

1. **Header**：姓名 + 一句话定位 + 当前在做的事；
2. **一行社交徽章**：GitHub、邮箱、博客、LinkedIn（最多 4 个社交链接与主页设置保持一致）；
3. **技术栈**：skillicons 一行或 shields 徽章一行；
4. **统计卡片**：2–3 张（统计 + 语言 + streak/活动图）；
5. **精选项目**：用文字链接 + 一句话说明，比单纯 pin 更可控；
6. **可选**：贪吃蛇、打字机、Spotify 等个性化元素；
7. **联系方式 / 折叠区**。

### 7.4 最小可用模板

```md
<h1 align="center">Hi, I'm Your Name 👋</h1>

<p align="center">
  <a href="https://your-blog.example.com"><img src="https://img.shields.io/badge/Blog-FF5722?style=for-the-badge\&logo=googlechrome\&logoColor=white" alt="Blog" /></a>
  <a href="mailto:you@example.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge\&logo=gmail\&logoColor=white" alt="Email" /></a>
  <a href="https://www.linkedin.com/in/your-name/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white" alt="LinkedIn" /></a>
</p>

<p align="center">
  前端开发 / 开源爱好者，关注 Web 性能与开发者工具。
</p>

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,react,nodejs,python,docker,git\&perline=6" alt="Tech Stack" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=YOUR\_NAME\&show\_icons=true\&theme=tokyonight\&hide\_border=true" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api?username=YOUR\_NAME\&show\_icons=true\&theme=default\&hide\_border=true" />
    <img src="https://github-readme-stats.vercel.app/api?username=YOUR\_NAME\&show\_icons=true\&theme=default\&hide\_border=true" alt="GitHub Stats" />
  </picture>
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=YOUR\_NAME\&layout=compact\&theme=tokyonight\&hide\_border=true" alt="Top Languages" />
</p>

### 🚀 精选项目

- \[项目名](链接) — 一句话说明它解决什么问题
- \[项目名](链接) — 一句话说明它解决什么问题

<details>
  <summary>📫 联系方式</summary>

  - Email: you@example.com
  - Blog: https://your-blog.example.com
</details>
```

### 7.5 新手路线

1. **第 0 步**：创建 `<username>/<username>` 公开仓库 + README；补全头像、bio、4 个社交链接、6 个置顶仓库。
2. **第 1 步**：加一行社交徽章 + 一行技术栈图标 + 一张统计卡。
3. **第 2 步**：加 `<picture>` 深浅色适配；需要动态效果再加贪吃蛇或打字机。
4. **第 3 步**：把"精选项目"写成可读的文字列表，定期维护；删掉不必要、加载慢或经常挂的卡片。

\---

## 8\. 最佳实践与常见坑

1. **先资料、后 README。** 头像、bio、置顶仓库的信息价值高于任意一张统计卡。
2. **控制卡片数量。** 2–3 张即可；每多一张图片，就多一个第三方依赖和加载失败点。
3. **深色/浅色都要看。** 用 `<picture>` 或同主题卡片；截图检查 GitHub 的 Light/Dark 两种模式。
4. **第三方服务会迁移、限流、停服。** streak-stats、typing-svg、activity-graph 都曾因 Heroku 停服更换域名；公共 Vercel 实例是 best-effort。重要元素考虑自托管或改用仓库内生成的 SVG。
5. **图片缓存不是实时的。** GitHub Camo 与各服务的 `cache\_seconds` 都会延迟更新；改完图如果没变化，先等缓存过期。
6. **定时工作流有硬限制。** cron 为 UTC、最短 5 分钟；只在默认分支运行；公开仓库 60 天无活动会被自动禁用（需手动 Enable 或 push 提交）。
7. **Actions 写权限与密钥。** 自动提交需要 `contents: write`；PAT/API Key 放仓库 Secrets，不要写进 README 或代码。
8. **注意隐私。** 统计卡会暴露用户名；`count\_private` 的口径以服务方说明为准；不要在 README 里放邮箱以外的敏感信息。
9. **相对路径要小心。** 个人 profile 仓库通常没问题；组织 `.github/profile/README.md` 建议用 raw 绝对 URL。
10. **README 必须来自默认分支，文件名必须精确为 `README.md`。**
11. **访问量不是独立访客。** 每次加载都计数，别把它当 analytics。
12. **可访问性。** 给所有 `<img>` 写 `alt`；不要只用颜色传递信息。
13. **可读性优先。** 短段落、分区块、折叠长内容；表格在移动端容易溢出。
14. **不要做"徽章墙"。** 徽章应服务于信息，不是装饰；删掉你无法解释其含义的徽章。
15. **fork 的 profile 仓库不生效。** 必须是归你所有的 `<username>/<username>` 仓库。
16. **managed user accounts 不支持 Profile README。**

### 尚未完全验证 / 需以官方为准的点

* github-readme-stats 的长期维护状态与公共实例可用性：以仓库 README 当前说明为准。
* 组织主页 README 相对路径解析问题：来自社区 issue/PR 的验证，GitHub 官方文档未明确说明。
* README 文件大小上限、渲染性能的具体阈值：官方文档未在本次检索中确认。
* shields.io / Camo 的具体缓存时长：以服务端实际响应为准。

\---

## 9\. 参考链接汇总

### GitHub 官方

|内容|链接|
|-|-|
|Managing your profile README|[https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)|
|Personalize your profile|[https://docs.github.com/en/account-and-profile/tutorials/personalize-your-profile](https://docs.github.com/en/account-and-profile/tutorials/personalize-your-profile)|
|About your profile|[https://docs.github.com/en/account-and-profile/concepts/personal-profile](https://docs.github.com/en/account-and-profile/concepts/personal-profile)|
|Customizing your organization's profile|[https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile)|
|Quickstart for writing on GitHub|[https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github)|
|GitHub Actions schedule|[https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)|
|GFM 规范|[https://github.github.com/gfm/](https://github.github.com/gfm/)|
|github/markup|[https://github.com/github/markup](https://github.com/github/markup)|
|html-pipeline|[https://github.com/github/html-pipeline](https://github.com/github/html-pipeline)|
|深色/浅色图片（GitHub Blog）|[https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/](https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/)|

### 工具官方仓库

|工具|链接|
|-|-|
|shields.io|[https://shields.io/](https://shields.io/) / [https://github.com/badges/shields](https://github.com/badges/shields)|
|Simple Icons|[https://simpleicons.org/](https://simpleicons.org/)|
|github-readme-stats|[https://github.com/anuraghazra/github-readme-stats](https://github.com/anuraghazra/github-readme-stats)|
|github-readme-streak-stats|[https://github.com/DenverCoder1/github-readme-streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats)|
|github-profile-trophy|[https://github.com/ryo-ma/github-profile-trophy](https://github.com/ryo-ma/github-profile-trophy)|
|github-readme-activity-graph|[https://github.com/Ashutosh00710/github-readme-activity-graph](https://github.com/Ashutosh00710/github-readme-activity-graph)|
|lowlighter/metrics|[https://github.com/lowlighter/metrics](https://github.com/lowlighter/metrics)|
|github-profile-summary-cards|[https://github.com/vn7n24fzkq/github-profile-summary-cards](https://github.com/vn7n24fzkq/github-profile-summary-cards)|
|github-readme-tech-stack|[https://github.com/0l1v3rr/github-readme-tech-stack](https://github.com/0l1v3rr/github-readme-tech-stack)|
|skill-icons|[https://github.com/tandpfun/skill-icons](https://github.com/tandpfun/skill-icons)|
|snk（贪吃蛇）|[https://github.com/Platane/snk](https://github.com/Platane/snk)|
|readme-typing-svg|[https://github.com/DenverCoder1/readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg)|
|profile views counter|[https://github.com/antonkomarev/github-profile-views-counter](https://github.com/antonkomarev/github-profile-views-counter)|
|spotify-github-profile|[https://github.com/kittinan/spotify-github-profile](https://github.com/kittinan/spotify-github-profile)|
|waka-readme-stats|[https://github.com/anmol098/waka-readme-stats](https://github.com/anmol098/waka-readme-stats)|

### 模板与合集

|资源|链接|
|-|-|
|awesome-github-profile-readme|[https://github.com/abhisheknaiidu/awesome-github-profile-readme](https://github.com/abhisheknaiidu/awesome-github-profile-readme)|
|awesome-README-templates|[https://github.com/elangosundar/awesome-README-templates](https://github.com/elangosundar/awesome-README-templates)|
|GitHub Profile README Generator|[https://github.com/rahuldkjain/github-profile-readme-generator](https://github.com/rahuldkjain/github-profile-readme-generator)|
|生成器在线版|[https://rahuldkjain.github.io/gh-profile-readme-generator/](https://rahuldkjain.github.io/gh-profile-readme-generator/)|



