# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Claude Code plugin repository named "plugins". It provides custom skills and commands for Claude Code, including an AI news collector that gathers and formats AI-related content from Reddit for publication.

## Repository Structure

The repository follows the Claude Code plugin architecture with the following directories:

- `.claude-plugin/` - Plugin metadata and configuration
  - `plugin.json` - Plugin manifest with name, description, version, and author information
- `commands/` - Custom slash commands (e.g., `/greet`, `/hello`)
- `hooks/` - Event hooks that execute in response to Claude Code events
- `skills/` - Reusable skill modules that can be invoked during conversations
- `agents/` - Specialized agent configurations for specific tasks

## Plugin Configuration

The plugin is configured via `.claude-plugin/plugin.json`:
- **Name**: plugins
- **Description**: 学习基础的问候插件 (Learning basic greeting plugin)
- **Version**: 1.0.0
- **Author**: Xia Zhao

## Development

When adding new functionality to this plugin:

1. **Slash Commands**: Create markdown files in `commands/` directory. Each file defines a command that users can invoke with `/command-name`.

2. **Hooks**: Add hook scripts in `hooks/` directory to respond to Claude Code events (e.g., before/after tool calls, on file edits).

3. **Skills**: Create skill definitions in `skills/` directory for specialized capabilities that can be invoked during conversations.

4. **Agents**: Define custom agent configurations in `agents/` directory for task-specific automation.

## Available Skills and Commands

### 1. AI News Collector

**Skill**: `ai-news-collector`
**Command**: `/collect-ai-news`

Automatically collects the latest AI news from Reddit (past 24 hours) and generates a formatted Chinese article suitable for WeChat Official Accounts.

**What it does**:
1. Scrapes hot posts from AI-related subreddits (r/MachineLearning, r/artificial, r/LocalLLaMA, r/ArtificialIntelligence)
2. Filters and categorizes content into: Research Progress, Product Launches, Industry News, Technical Breakthroughs
3. Translates and summarizes key points in Chinese
4. Generates an HTML file with WeChat-friendly formatting
5. Saves to `output/ai-news-YYYY-MM-DD.html`

**Usage**:
```bash
/collect-ai-news
```

**Data Sources**: Reddit (4 subreddits)
**Language**: Chinese output
**Format**: HTML for WeChat Official Accounts
**Minimum threshold**: Posts with 50+ upvotes
**Output location**: `output/` directory in the current working directory

See `skills/ai-news-collector/` for detailed implementation instructions.

**Note**: Due to WebFetch restrictions on Reddit, this skill currently cannot be used directly. Use `ai-news-organizer` instead.

### 2. AI News Organizer

**Skill**: `ai-news-organizer`
**Command**: `/organize-ai-news`

Intelligent organizer that accepts manually provided AI news content and generates structured WeChat articles.

**What it does**:
1. Accepts AI news content in various formats (lists, paragraphs, detailed info)
2. Intelligently categorizes content into: Research, Products, Industry News, Applications
3. Extracts 3-5 key points for each item
4. Optimizes titles and enhances content quality
5. Automatically deduplicates and merges similar content
6. Generates WeChat-friendly HTML articles

**Supported input formats**:
- Simple lists: "1. OpenAI releases GPT-5"
- Lists with links: "OpenAI GPT-5 - https://..."
- Detailed format with source, time, summary
- Plain text paragraphs

**Usage**:
```bash
/organize-ai-news
# Then paste your AI news content
```

**Features**:
- 🤖 AI-powered content analysis and categorization
- ✍️ Automatic key point extraction
- 💡 Title optimization and content enhancement
- 🔄 Deduplication and similarity detection
- 📊 Quality assessment and importance ranking
- 📱 WeChat Official Accounts HTML output

**Output location**: `output/` directory in the current working directory

See `skills/ai-news-organizer/` for detailed usage instructions.

### 3. WeChat Publisher

**Skill**: `wechat-publisher`
**Command**: `/wechat-publish`

Intelligent WeChat Official Accounts article publisher with AI-powered content analysis and optimization.

**What it does**:
1. Reads and analyzes article content (HTML files)
2. Generates engaging article summaries automatically
3. Provides title optimization suggestions
4. Validates HTML format and content compliance
5. Publishes articles directly to WeChat Official Accounts via API
6. Supports cover image upload and comment settings

**Usage**:
```bash
# Basic usage
/wechat-publish 发布 article.html

# With detailed parameters
/wechat-publish 发布文章 article.html，标题"技术分享"，作者"张三"，使用 cover.jpg 作为封面

# AI analysis and optimization
/wechat-publish 帮我分析 article.html 并发布，需要生成吸引人的摘要

# With comment settings
/wechat-publish 发布 article.html，开启评论，仅粉丝可评论
```

**Requirements**:
- WeChat Official Account AppID and AppSecret
- IP whitelist configuration on WeChat platform
- Python dependencies: `pip install -r skills/wechat-publisher/requirements.txt`
- Configuration file: `skills/wechat-publisher/config/wechat_config.json`

**Features**:
- 🤖 AI content analysis and quality assessment
- ✍️ Automatic summary generation
- 💡 Title optimization suggestions
- ✅ HTML format validation
- 🚀 One-click publishing
- 📸 Cover image support
- 💬 Comment settings control

See `skills/wechat-publisher/` for detailed setup and usage instructions.

### 4. Git Safe Commit

**Skill**: `git-safe-commit`
**Command**: `/git-commit`

Secure Git commit workflow with automatic sensitive information scanning.

**What it does**:
1. Checks Git repository status and lists all changes
2. Scans for sensitive information (API keys, tokens, passwords, private keys, etc.)
3. Creates new branches (optional)
4. Commits changes with standardized commit messages
5. Pushes to remote repository with safety checks
6. Warns before pushing to main/master branches

**Supported sub-commands**:
- Create branch: `/git-commit 创建分支 feature/new-feature`
- Scan only: `/git-commit 扫描敏感信息`
- Commit and push: `/git-commit 提交到 main，消息"发布 v1.0.0"`

**Usage**:
```bash
# Quick commit
/git-commit 提交消息"添加新功能"

# Create branch and commit
/git-commit 创建分支 feature/ai-news，提交消息"添加 AI 资讯收集器"

# Commit to main
/git-commit 提交到 main，消息"发布新版本"
```

**Security features**:
- 🔍 Detects 10+ types of sensitive information patterns
- ⚠️ Blocks commit if sensitive data is found
- 📋 Shows all files to be committed
- 🛡️ Configurable sensitive pattern detection
- 🚨 Warns before pushing to main/master

**Detected sensitive patterns**:
- API Keys and Tokens
- Passwords and Credentials
- Private Keys (RSA, SSH)
- AWS/GitHub/WeChat credentials
- Database connection strings
- JWT tokens
- Internal IP addresses

See `skills/git-safe-commit/` for detailed usage instructions.

## Notes

- This is a learning/study project for understanding Claude Code plugin architecture
- The AI news collector skill is fully implemented and ready to use
- No API keys required - uses web scraping via WebFetch tool
