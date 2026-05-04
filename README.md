Content-Research-Assistant
内容研究助手
# Hot Content Crawler

自动抓取 Twitter / 知乎 热门内容并同步到 Notion。

## Features

- 多关键词搜索
- 自动写入 Notion
- GitHub Actions 定时运行

## Setup

### 1. Clone

```bash
git clone your_repo_url
```

### 2. Add GitHub Secrets

Repository -> Settings -> Secrets -> Actions

Add:

- NOTION_TOKEN
- DATABASE_ID

### 3. Run

手动运行：

Actions -> Run workflow
