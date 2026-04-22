# Claude Code Plugin - AI 内容工作流

这是一个 Claude Code 插件，提供从内容收集到发布的完整自动化工作流，包括 AI 资讯收集和微信公众号智能发布功能。

## 功能特性

### 📰 AI 资讯收集器

自动从 Reddit AI 社区收集最新 24 小时的热门资讯，整理成结构化的中文文章。

**主要功能：**
- 🔍 从 4 个主要 AI subreddit 抓取热门内容
- 🏷️ 自动分类：研究进展、产品发布、行业动态、技术突破
- 🌐 英文内容自动翻译成中文
- 📱 生成微信公众号友好的 HTML 格式
- 💾 本地保存，方便复制粘贴

**注意**: 由于 WebFetch 访问限制，此功能目前无法使用。请使用下面的 **AI 资讯整理器**。

### ✨ AI 资讯整理器（推荐）

接收手动提供的 AI 资讯内容，智能分析、分类、提取要点并生成微信公众号文章。

**主要功能：**
- 📝 支持多种输入格式（列表、段落、详细信息）
- 🤖 AI 智能分析和分类
- ✍️ 自动提取 3-5 个关键要点
- 💡 标题优化和内容增强
- 🔄 自动去重和合并相似内容
- 📊 质量评估和重要性排序
- 📱 生成微信公众号 HTML 格式

### 🚀 微信公众号发布器

智能分析文章内容并直接发布到微信公众号，支持 AI 内容优化。

**主要功能：**
- 🤖 AI 智能分析文章内容和质量
- ✍️ 自动生成吸引人的摘要
- 💡 提供标题优化建议
- ✅ HTML 格式验证和内容检查
- 📸 支持封面图片上传
- 💬 评论设置控制（开启/关闭、仅粉丝）
- 🔐 安全的 API 认证和 token 管理

### 🔒 Git 安全提交

安全地提交代码到 Git 仓库，自动扫描敏感信息，防止泄露密钥和密码。

**主要功能：**
- 🌿 智能分支管理（创建/切换分支）
- 🔍 自动扫描 10+ 种敏感信息模式
- ✅ 规范的 commit message 格式
- 🚀 安全推送（main 分支前会确认）
- 📊 详细的操作报告和建议
- ⚠️ 发现敏感信息时自动阻止提交
- 🛡️ 可配置的安全检测规则

## 安装

1. 确保已安装 [Claude Code CLI](https://claude.ai/code)

2. 克隆或下载此插件到本地：
   ```bash
   git clone <repository-url>
   cd plugin
   ```

3. 插件会自动被 Claude Code 识别（通过 `.claude-plugin/plugin.json`）

## 使用方法

### AI 资讯整理器（推荐使用）

#### 快速开始

1. **启动命令**：
   ```bash
   /organize-ai-news
   ```

2. **提供资讯内容**：

   粘贴你收集的 AI 资讯（支持多种格式）：

   ```
   1. OpenAI 发布 GPT-5，性能大幅提升
   2. DeepMind 在蛋白质折叠研究上取得突破
   3. 微软宣布投资 100 亿美元发展 AI
   4. 百度文心一言用户突破 1 亿
   ...
   ```

3. **AI 自动处理**：
   - 智能分类（研究进展、产品发布、行业动态、技术应用）
   - 提取每条资讯的 3-5 个关键要点
   - 优化标题和内容
   - 去重和质量评估

4. **生成文章**：
   - 自动生成 HTML 文件：`output/ai-news-YYYY-MM-DD.html`
   - 微信公众号友好格式
   - 可直接复制粘贴发布

#### 支持的输入格式

**格式 1 - 简单列表**：
```
1. OpenAI 发布 GPT-5
2. DeepMind 新研究突破
```

**格式 2 - 带链接**：
```
OpenAI GPT-5 发布 - https://openai.com/...
谷歌 Gemini 更新 - https://google.com/...
```

**格式 3 - 详细信息**：
```
【标题】OpenAI 发布 GPT-5
【来源】OpenAI 官方博客
【时间】2026-04-22
【摘要】性能提升 3 倍，支持更长上下文...
```

**格式 4 - 纯文本**：
```
今天看到几个有趣的 AI 新闻。OpenAI 发布了 GPT-5...
```

#### 资讯来源建议

你可以从以下渠道收集 AI 资讯：
- 今日头条 AI 话题
- 微信公众号（机器之心、新智元、量子位等）
- 知乎 AI 话题
- 科技新闻网站（36kr、InfoQ、CSDN 等）
- 朋友圈分享
- 微博热搜

### AI 资讯收集器（目前不可用）

#### 快速开始

```bash
/collect-ai-news
```

**注意**：由于 Claude Code 的 WebFetch 工具对 Reddit 有访问限制，此功能目前无法直接使用。建议使用上面的 **AI 资讯整理器** 代替。

### 输出示例

```
✅ AI 资讯收集完成！

📊 收集统计：
━━━━━━━━━━━━━━━━━━━━━━━
总帖子数：67 个
筛选后：28 个

分类结果：
🔬 研究进展：9 条
🚀 产品发布：11 条
📰 行业动态：5 条
💡 技术突破：3 条

📄 文章已生成
━━━━━━━━━━━━━━━━━━━━━━━
文件：output/ai-news-2026-04-22.html

💡 使用提示：
1. 在浏览器中打开 HTML 文件预览
2. 全选内容（Cmd/Ctrl + A）
3. 复制到微信公众号编辑器
4. 根据需要调整格式和内容
```

#### 手动发布到微信公众号

1. 在浏览器中打开生成的 HTML 文件
2. 全选页面内容（`Cmd/Ctrl + A`）
3. 复制（`Cmd/Ctrl + C`）
4. 登录微信公众号后台
5. 新建图文消息
6. 在编辑器中粘贴（`Cmd/Ctrl + V`）
7. 根据需要调整格式、添加封面图等
8. 保存并发布

### 微信公众号发布器

#### 配置设置

1. **安装 Python 依赖**：
   ```bash
   cd skills/wechat-publisher
   pip install -r requirements.txt
   ```

2. **配置微信公众号信息**：
   ```bash
   cp config/wechat_config.json.example config/wechat_config.json
   ```

   编辑 `config/wechat_config.json`：
   ```json
   {
     "appid": "你的AppID",
     "secret": "你的AppSecret"
   }
   ```

3. **配置 IP 白名单**（重要）：
   ```bash
   # 获取当前 IP
   curl ifconfig.me

   # 登录微信公众平台添加 IP：
   # https://mp.weixin.qq.com/ → 开发 → 基本配置 → IP 白名单
   ```

#### 使用方法

**基本用法**：
```bash
/wechat-publish 发布 article.html
```

**指定详细参数**：
```bash
/wechat-publish 发布文章 article.html，标题"技术分享"，作者"张三"，使用 cover.jpg 作为封面
```

**AI 分析和优化**：
```bash
/wechat-publish 帮我分析 article.html 并发布，需要生成吸引人的摘要和标题优化建议
```

**开启评论**：
```bash
/wechat-publish 发布 article.html，标题"如何学习编程"，开启评论，仅粉丝可评论
```

#### AI 自动优化功能

使用微信发布器时，AI 会自动：
- 📖 读取和分析文章内容
- 🎯 评估内容质量和完整性
- ✍️ 生成吸引人的摘要（如果未提供）
- 💡 提供标题优化建议
- ✅ 检查 HTML 格式和内容规范
- 🔍 在发布前展示预览并确认
- 🚀 执行发布并反馈结果
- 🛠️ 智能错误处理和问题解决

### 完整工作流程示例

**从收集到发布的完整流程**：

```bash
# 1. 整理 AI 资讯（手动提供内容）
/organize-ai-news
# [粘贴你收集的资讯列表]

# 2. 分析并发布到微信公众号
/wechat-publish 帮我分析 output/ai-news-2026-04-22.html 并发布
```

Claude 会自动完成整个流程，包括内容分类、要点提取、优化、摘要生成和发布！

### Git 安全提交

#### 快速提交

```bash
/git-commit 提交消息"完成 AI 资讯整理功能"
```

#### 创建分支并提交

```bash
/git-commit 创建分支 feature/git-safe-commit，提交消息"添加 Git 安全提交功能"
```

#### 提交到 main 分支

```bash
/git-commit 提交到 main，消息"发布 v1.0.0"
```

#### 仅扫描敏感信息

```bash
/git-commit 扫描敏感信息
```

#### 工作流程

1. **检查 Git 状态** - 列出所有修改的文件
2. **扫描敏感信息** - 检测 API keys、密码、私钥等
3. **创建分支**（可选） - 基于当前分支创建新分支
4. **提交修改** - 使用规范的 commit message
5. **推送到远程** - 安全推送，main 分支会确认

#### 自动检测的敏感信息

- ✅ API Keys 和 Tokens (api_key, access_token, bearer_token)
- ✅ 密码 (password, passwd, pwd)
- ✅ 私钥 (RSA PRIVATE KEY, SSH KEY)
- ✅ AWS Credentials (AKIA...)
- ✅ GitHub Tokens (ghp_, gho_, ghs_)
- ✅ 数据库连接串 (mongodb://, mysql://, postgres://)
- ✅ 微信/支付宝密钥 (appid, appsecret)
- ✅ JWT Tokens
- ✅ 通用 Secret (secret_key, client_secret)
- ✅ 内网 IP 地址

#### 安全输出示例

**发现敏感信息时**：
```
⚠️  发现敏感信息！
━━━━━━━━━━━━━━━━━━━━━━━
文件：config/wechat_config.json
行号：3
内容：  "secret": "sk_1234567890abcdef"
类型：API Secret

⛔ 提交已阻止！

建议操作：
1. 将敏感信息移到环境变量
2. 将配置文件添加到 .gitignore
3. 使用占位符替代真实值
```

**成功提交时**：
```
🎉 Git 提交完成！
━━━━━━━━━━━━━━━━━━━━━━━
📊 操作摘要：
  ✅ 安全检查通过（0 个敏感信息）
  ✅ 创建分支：feature/git-safe-commit
  ✅ 提交文件：8 个
  ✅ 推送到远程：origin/feature/git-safe-commit

📝 提交信息：
  feat: 添加 Git 安全提交 skill

🔗 下一步建议：
  • 创建 Pull Request：gh pr create
  • 查看提交历史：git log --oneline -5
```

## 内容来源

### 推荐的 AI 资讯来源

你可以从以下渠道收集 AI 资讯，然后使用 `/organize-ai-news` 整理：

**中文平台**：
- 今日头条 AI 话题
- 微信公众号：机器之心、新智元、量子位、AI科技大本营
- 知乎 AI 话题
- 36kr、InfoQ、CSDN 等科技媒体
- 微博热搜
- 虎嗅、钛媒体

**英文平台**（可翻译后整理）：
- Hacker News
- Reddit AI 社区
- Medium AI 专栏
- Twitter/X AI 话题
- ArXiv 论文

**其他来源**：
- 朋友圈分享
- 技术会议和研讨会
- 公司官方博客
- 技术论坛和社区

## 文章结构

生成的文章包含以下部分：

```
🤖 AI 资讯日报
├── 📊 今日概览（统计信息）
├── 🔬 研究进展
│   └── [各条研究资讯]
├── 🚀 产品发布
│   └── [各条产品资讯]
├── 📰 行业动态
│   └── [各条行业资讯]
├── 💡 技术突破
│   └── [各条技术资讯]
└── 📌 页脚（生成时间、数据来源）
```

每条资讯包含：
- 📌 中文标题
- 👍 Upvotes 数和评论数
- 📝 3-5 个关键要点（中文）
- 🔗 原文链接

## 技术架构

### 插件结构

```
plugin/
├── .claude-plugin/
│   └── plugin.json                    # 插件元数据
├── commands/
│   ├── collect-ai-news.md             # /collect-ai-news 命令定义
│   ├── organize-ai-news.md            # /organize-ai-news 命令定义
│   ├── wechat-publish.md              # /wechat-publish 命令定义
│   └── git-commit.md                  # /git-commit 命令定义
├── skills/
│   ├── ai-news-collector/             # AI 资讯收集器 skill
│   │   ├── skill.md                   # Skill 定义
│   │   └── README.md                  # 使用说明
│   ├── ai-news-organizer/             # AI 资讯整理器 skill
│   │   ├── skill.md                   # Skill 定义
│   │   └── README.md                  # 使用说明
│   ├── git-safe-commit/               # Git 安全提交 skill
│   │   ├── skill.md                   # Skill 定义
│   │   └── README.md                  # 使用说明
│   └── wechat-publisher/              # 微信公众号发布器 skill
│       ├── src/
│       │   ├── wechat_publisher.py    # 发布脚本
│       │   └── generate_cover.py      # 封面生成
│       ├── config/
│       │   └── wechat_config.json.example
│       ├── docs/                      # 详细文档
│       ├── examples/                  # 示例文件
│       ├── plugin/
│       │   ├── skill.md               # Skill 定义
│       │   └── skill.sh               # 执行入口
│       ├── requirements.txt           # Python 依赖
│       └── README.md                  # 详细说明
├── hooks/                             # 事件钩子（待扩展）
├── agents/                            # 自定义 agent（待扩展）
├── output/                            # 生成的 HTML 文件输出目录
├── CLAUDE.md                          # Claude Code 工作指南
└── README.md                          # 本文件
```

### 工作流程

**AI 资讯收集器流程**：

```mermaid
graph TD
    A[用户执行 /collect-ai-news] --> B[调用 ai-news-collector skill]
    B --> C[WebFetch 抓取 Reddit 数据]
    C --> D[提取帖子信息 JSON]
    D --> E[AI 分析和分类]
    E --> F[翻译和要点提取]
    F --> G[生成 HTML 文章]
    G --> H[保存到 output/ 目录]
    H --> I[输出统计和使用提示]
```

**微信发布器流程**：

```mermaid
graph TD
    A[用户执行 /wechat-publish] --> B[调用 wechat-publisher skill]
    B --> C[读取文章文件]
    C --> D[AI 分析内容质量]
    D --> E[生成摘要和优化建议]
    E --> F[展示预览并确认]
    F --> G{用户确认?}
    G -->|是| H[调用 Python 脚本]
    G -->|否| I[修改参数]
    I --> E
    H --> J[获取 access_token]
    J --> K[上传封面图片]
    K --> L[创建文章草稿]
    L --> M[发布到微信公众号]
    M --> N[返回发布结果]
```

**完整自动化流程**：

```mermaid
graph LR
    A[收集 AI 资讯] --> B[生成 HTML 文章]
    B --> C[AI 分析优化]
    C --> D[发布到微信公众号]
    D --> E[完成!]
```

### 使用的 Claude Code 工具

**AI 资讯收集器**：
- **WebFetch**: 抓取 Reddit 网页内容
- **Write**: 保存生成的 HTML 文件
- **Bash**: 创建输出目录

**微信公众号发布器**：
- **Read**: 读取文章文件内容
- **Bash**: 执行 Python 发布脚本
- **AI 分析**: 内容质量评估、摘要生成、标题优化

## 配置选项

当前版本使用固定配置，未来可扩展的配置项：

- `time_range`: 时间范围（目前固定为 24 小时）
- `min_upvotes`: 最小 upvotes 数（目前固定为 50）
- `subreddits`: 自定义 subreddit 列表
- `categories`: 自定义分类标签
- `language`: 输出语言（目前固定为中文）
- `output_format`: 输出格式（目前固定为微信公众号 HTML）

## 注意事项

### 网络访问

- 需要能够访问 Reddit（`old.reddit.com`）
- 某些地区可能需要配置代理
- 使用网页抓取而非 API，可能受到访问限制

### 内容质量

- **建议人工审核**：生成的文章应在发布前进行审核
- **时效性**：Reddit 的"24 小时热门"基于相对时间
- **翻译准确性**：AI 翻译可能需要人工校对
- **链接可用性**：部分外链可能需要特殊网络访问

### 使用限制

- 每次运行生成一个 HTML 文件
- 重复运行会覆盖同一天的文件
- 不支持自动发布到微信公众号（需手动复制）

## 常见问题

### AI 资讯收集器

#### Q: 为什么收集到的内容很少？

A: 可能的原因：
1. Reddit 访问受限（尝试使用代理）
2. 当天确实没有太多高质量内容（≥50 upvotes）
3. WebFetch 工具遇到限流

#### Q: 可以修改时间范围吗？

A: 当前版本固定为 24 小时。如需自定义，可编辑 `skills/ai-news-collector.md` 中的 URL 参数（将 `t=day` 改为 `t=week` 或 `t=month`）。

#### Q: 可以添加更多数据源吗？

A: 可以！编辑 `skills/ai-news-collector.md`，在"第 1 步"中添加更多 subreddit URL，或添加其他网站的抓取逻辑。

### 微信公众号发布器

#### Q: 如何获取微信公众号的 AppID 和 AppSecret？

A:
1. 登录微信公众平台 (https://mp.weixin.qq.com/)
2. 进入"开发" → "基本配置"
3. 在"开发者ID(AppID)"和"开发者密码(AppSecret)"处查看
4. 如果 AppSecret 忘记，可以重置（注意：重置后旧的会失效）

#### Q: 遇到 IP 白名单错误（错误码 40164）怎么办？

A:
1. 获取当前 IP：`curl ifconfig.me`
2. 登录微信公众平台
3. 进入"开发" → "基本配置" → "IP 白名单"
4. 点击"修改"，添加你的 IP 地址
5. 保存后等待几分钟生效

#### Q: 发布失败，提示每日发布次数限制（错误码 45009）？

A: 微信公众号有每日发布次数限制：
- 订阅号：每天 1 次
- 服务号：每月 4 次

解决方案：
1. 等待第二天再发布
2. 或使用草稿功能（不计入发布次数）

#### Q: 图片上传失败怎么办？

A: 检查以下事项：
1. 图片大小是否 ≤ 2MB
2. 图片格式是否为 JPG 或 PNG
3. 图片文件路径是否正确
4. 是否有读取图片文件的权限

#### Q: 生成的 HTML 在微信公众号中格式错乱？

A: 微信公众号对 CSS 支持有限。如果遇到格式问题：
1. 使用微信公众号的"格式刷"功能
2. 手动调整部分样式
3. 或使用第三方排版工具（如秀米、135编辑器）

### 通用问题

#### Q: 可以定时自动运行吗？

A: 当前需要手动执行。如需定时运行，可以：
1. 使用 cron job 调用 Claude Code
2. 或开发 hook 实现定时触发
3. 或使用 GitHub Actions 等 CI/CD 工具

#### Q: 两个 skill 可以串联使用吗？

A: 可以！完整工作流程：
```bash
# 1. 收集资讯
/collect-ai-news

# 2. 发布到微信
/wechat-publish 分析并发布 output/ai-news-2026-04-22.html
```

## 未来改进计划

### AI 资讯收集器
- [ ] 支持更多数据源（Hacker News, Twitter/X, ArXiv）
- [ ] 添加 Reddit API 支持（更稳定、更快）
- [ ] 自定义配置文件（时间范围、subreddit、分类等）
- [ ] 支持英文输出
- [ ] 图片抓取和处理
- [ ] 内容去重和相似度检测
- [ ] 趋势分析和热点识别

### 微信公众号发布器
- [ ] 支持批量发布多篇文章
- [ ] 自动生成封面图（基于文章内容）
- [ ] 定时发布功能
- [ ] 草稿管理和版本控制
- [ ] 发布历史记录和分析
- [ ] 支持发布到多个公众号
- [ ] 评论自动回复功能

### 完整工作流
- [ ] 一键式自动化流程（收集→优化→发布）
- [ ] 定时任务和自动化（每日/每周自动运行）
- [ ] 邮件通知和报告
- [ ] 多平台发布（微信、公众号、博客等）
- [ ] 内容质量评分和推荐
- [ ] A/B 测试标题和摘要

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

## 作者

Xia Zhao

---

**提示**: 这是一个学习项目，用于探索 Claude Code 插件开发。欢迎 fork 和自定义！
