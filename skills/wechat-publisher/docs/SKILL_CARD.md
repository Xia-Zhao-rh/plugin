# 微信公众号智能发布 Skill 快速参考

## 🎯 一句话介绍
使用 AI 智能分析和发布文章到微信公众号的 Claude Code Agent Skill。

## 📦 Skill 信息

| 属性 | 值 |
|------|-----|
| **名称** | wechat-publisher |
| **版本** | 1.0.0 |
| **命令** | `/wechat-publish` |
| **类型** | Agent Skill |
| **依赖** | Python 3.7+, requests |

## ⚡ 快速使用

### 基本用法
```
/wechat-publish 发布 example_article.html
```

### 带参数
```
/wechat-publish 发布 article.html，标题"技术分享"，作者"张三"，使用 cover.jpg 作为封面
```

### AI 优化
```
/wechat-publish 分析 article.html 并发布，需要生成摘要和优化建议
```

## 🎨 核心功能

| 功能 | 说明 |
|------|------|
| 📖 内容分析 | 自动读取和分析文章质量 |
| ✍️ 摘要生成 | AI 生成吸引人的文章摘要 |
| 💡 标题优化 | 提供 2-3 个优化建议 |
| ✅ 格式检查 | 检查 HTML 和内容规范 |
| 🔍 发布预览 | 展示完整信息后确认 |
| 🚀 一键发布 | 自动上传、创建、发布 |
| 🛠️ 智能错误处理 | 分析问题并提供方案 |

## 📋 AI 工作流

```
理解需求 → 读取文章 → 内容分析 → 生成摘要 →
标题优化 → 格式检查 → 展示预览 → 等待确认 →
执行发布 → 反馈结果
```

## 🔧 配置要求

### 必需文件
- ✅ `wechat_config.json` - 微信凭据
- ✅ `.claude/settings.json` - 启用 Skill
- ✅ `wechat_publisher.py` - 发布脚本

### 配置步骤
```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置微信
cp wechat_config.json.example wechat_config.json
# 编辑填入 appid 和 secret

# 3. 启用 Skill
cp .claude/settings.json.example .claude/settings.json
```

## 💬 示例对话

### 场景 1：简单发布
```
你: /wechat-publish 发布 article.html
AI: 好的，让我分析这篇文章...
    标题：技术分享
    字数：500 字
    已生成摘要：本文介绍...
    是否确认发布？
你: yes
AI: 发布成功！
```

### 场景 2：优化建议
```
你: /wechat-publish 发布 article.html，标题"学习笔记"
AI: 标题"学习笔记"比较普通，建议：
    1. "深入浅出：我的技术学习之路"
    2. "从零到一：完整学习指南"
    选择哪个或保持原标题？
```

## 🎓 智能功能详解

### 摘要生成策略
- 提取核心观点
- 50-120 字简洁有力
- 吸引人的语言
- 突出文章价值

### 标题优化原则
- 清晰明确
- 引发好奇
- 包含关键词
- 突出独特性

### 内容检查清单
- ✅ HTML 格式正确
- ✅ 无敏感词汇
- ✅ 段落结构清晰
- ✅ 图片引用有效
- ✅ 符合微信规范

## 🚨 常见问题

| 问题 | 解决方案 |
|------|----------|
| 命令无效 | 检查 `.claude/settings.json` |
| 配置不存在 | 创建 `wechat_config.json` |
| Token 失败 | 验证 appid/secret 正确性 |
| 发布限制 | 每天最多 8 条 |
| 图片过大 | 需 ≤ 2MB |

## 📚 文档索引

| 文档 | 用途 |
|------|------|
| `README.md` | 完整使用指南 |
| `QUICKSTART.md` | 5 分钟快速开始 |
| `PROJECT_STRUCTURE.md` | 项目结构说明 |
| `.claude/plugins/wechat-publisher/README.md` | Skill 详细文档 |
| `SKILL_CARD.md` | 本快速参考 |

## 🎯 使用技巧

1. **首次使用**：用 `example_article.html` 测试
2. **自然交互**：用自然语言描述需求
3. **让 AI 优化**：请求标题和摘要优化
4. **检查预览**：发布前仔细确认信息
5. **保存记录**：本地备份重要文章

## 🔗 相关链接

- 微信公众平台：https://mp.weixin.qq.com/
- Claude Code 文档：https://claude.com/claude-code
- GitHub 仓库：[添加你的仓库链接]

## 📊 统计信息

- **代码行数**：318 行（Python）+ 129 行（Skill）
- **文档页数**：5 个文档文件
- **功能数量**：7 个核心智能功能
- **支持命令**：1 个（`/wechat-publish`）

---

**快速开始**: `cp wechat_config.json.example wechat_config.json` → 填入凭据 → `/wechat-publish 发布 example_article.html`
