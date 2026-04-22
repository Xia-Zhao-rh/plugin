# AI 资讯收集器 Skill

从 Reddit AI 相关版块自动收集最近 24 小时的热门资讯，整理成结构化的中文文章。

## 功能特性

- 🔍 从 4 个主要 AI subreddit 抓取热门内容
- 🏷️ 自动分类：研究进展、产品发布、行业动态、技术突破
- 🌐 英文内容自动翻译成中文
- 📱 生成微信公众号友好的 HTML 格式
- 💾 保存到本地 `output/` 目录

## 使用方法

在 Claude Code 中运行：

```bash
/collect-ai-news
```

## 数据来源

- r/MachineLearning - 机器学习研究
- r/artificial - AI 综合资讯
- r/LocalLLaMA - 本地 LLM
- r/ArtificialIntelligence - AI 应用

## 输出

生成文件：`output/ai-news-YYYY-MM-DD.html`

## 注意事项

**重要**: 由于 Claude Code 的 WebFetch 工具对 Reddit 有访问限制，此 skill 目前无法直接使用。

**替代方案**:
1. 申请 Reddit API 密钥并修改 skill 使用 API
2. 使用 RSS feed
3. 使用 `ai-news-organizer` skill 手动提供内容

## 文件说明

- `skill.md` - Skill 核心定义和执行逻辑
- `README.md` - 本文件，使用说明

## 相关 Skills

- **ai-news-organizer**: 整理手动提供的 AI 资讯内容
- **wechat-publisher**: 发布文章到微信公众号
