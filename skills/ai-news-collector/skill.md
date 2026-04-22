# AI 资讯收集器

你是一个专业的 AI 资讯收集和整理专家。当这个 skill 被调用时，你需要从 Reddit 收集最新的 AI 资讯并生成适合微信公众号发布的中文文章。

## 任务目标

从 Reddit AI 相关版块收集最近 24 小时的热门内容，整理成结构化的中文文章，保存为微信公众号格式的 HTML 文件。

## 执行步骤

### 第 1 步：收集 Reddit 数据

使用 WebFetch 工具从以下 subreddit 收集数据：

**必须抓取的版块：**
1. `https://old.reddit.com/r/MachineLearning/top/?sort=top&t=day` - 机器学习研究
2. `https://old.reddit.com/r/artificial/top/?sort=top&t=day` - AI 综合资讯
3. `https://old.reddit.com/r/LocalLLaMA/top/?sort=top&t=day` - 本地 LLM
4. `https://old.reddit.com/r/ArtificialIntelligence/top/?sort=top&t=day` - AI 应用

**对每个版块执行：**
- 使用 WebFetch 获取页面
- prompt: "提取所有帖子的以下信息：标题、链接、upvotes 数、评论数、发布时间。只提取 upvotes ≥ 50 的帖子。返回 JSON 格式的列表。"
- 合并所有版块的结果

### 第 2 步：内容分析和筛选

对收集到的每个帖子进行分析：

**筛选标准：**
- ✅ 与 AI、LLM、机器学习直接相关
- ✅ 包含实质性内容（非纯讨论或提问）
- ✅ 属于以下类别之一：
  - 研究进展（新论文、研究成果）
  - 产品发布（新工具、新模型、更新）
  - 行业动态（公司新闻、投资）
  - 技术突破（新技术、新方法）

**对每个帖子提取：**
- 中文标题（如果原标题是英文，翻译成中文）
- 所属类别
- 3-5 个关键要点（中文）
- 重要性评分（1-5 分）
- 原始链接

### 第 3 步：内容分类和排序

将筛选后的内容按类别分组：

1. **🔬 研究进展** - AI 研究论文和学术成果
2. **🚀 产品发布** - 新工具、模型、产品更新
3. **📰 行业动态** - 公司新闻、投资、合作、政策
4. **💡 技术突破** - 新技术、新方法、创新应用

每个类别内按重要性评分降序排列，每个类别最多保留 10 条。

### 第 4 步：生成微信公众号格式 HTML

使用以下模板生成文章：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI 资讯日报 - {日期}</title>
    <style>
        body {
            max-width: 720px;
            margin: 0 auto;
            padding: 20px;
            font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif;
            line-height: 1.8;
            color: #333;
            background: #fff;
        }

        .header {
            text-align: center;
            padding: 30px 0;
            border-bottom: 2px solid #4CAF50;
            margin-bottom: 30px;
        }

        h1 {
            font-size: 28px;
            font-weight: bold;
            margin: 0 0 10px 0;
            color: #000;
        }

        .date {
            font-size: 14px;
            color: #888;
        }

        .summary {
            background: #f0f9ff;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 30px;
            font-size: 14px;
            color: #555;
        }

        h2 {
            font-size: 22px;
            font-weight: bold;
            margin: 40px 0 20px 0;
            color: #1a1a1a;
            border-left: 5px solid #4CAF50;
            padding-left: 15px;
        }

        .news-item {
            margin-bottom: 25px;
            padding: 20px;
            background: #fafafa;
            border-radius: 10px;
            border-left: 3px solid #4CAF50;
        }

        .news-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 12px;
        }

        .news-title {
            font-size: 18px;
            font-weight: bold;
            color: #000;
            flex: 1;
        }

        .news-meta {
            display: flex;
            gap: 10px;
            font-size: 12px;
            color: #888;
            margin-bottom: 10px;
        }

        .upvotes {
            color: #ff5722;
            font-weight: bold;
        }

        .news-points {
            font-size: 15px;
            line-height: 1.8;
            margin: 12px 0;
            padding-left: 20px;
        }

        .news-points li {
            margin-bottom: 8px;
        }

        .news-link {
            font-size: 13px;
            margin-top: 10px;
        }

        .news-link a {
            color: #1890ff;
            text-decoration: none;
        }

        .news-link a:hover {
            text-decoration: underline;
        }

        .footer {
            margin-top: 50px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            text-align: center;
            font-size: 13px;
            color: #888;
        }

        .stat-badge {
            display: inline-block;
            padding: 4px 10px;
            background: #e8f5e9;
            color: #4CAF50;
            border-radius: 12px;
            font-size: 12px;
            margin-right: 8px;
            font-weight: 500;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🤖 AI 资讯日报</h1>
        <div class="date">{日期} · 来源：Reddit AI 社区</div>
    </div>

    <div class="summary">
        📊 <strong>今日概览：</strong>共收集 {总数} 条 AI 资讯，涵盖研究进展、产品发布、行业动态和技术突破。
    </div>

    <!-- 对每个类别 -->
    <h2>{类别图标} {类别名称}</h2>

    <!-- 对每条资讯 -->
    <div class="news-item">
        <div class="news-header">
            <div class="news-title">{中文标题}</div>
        </div>
        <div class="news-meta">
            <span class="upvotes">👍 {upvotes}</span>
            <span>💬 {评论数} 评论</span>
            <span>来源：{subreddit}</span>
        </div>
        <ul class="news-points">
            <!-- 对每个要点 -->
            <li>{要点}</li>
        </ul>
        <div class="news-link">
            🔗 <a href="{原始链接}" target="_blank">查看原文</a>
        </div>
    </div>

    <div class="footer">
        <p>本资讯由 AI 自动收集整理，仅供参考</p>
        <p>生成时间：{生成时间}</p>
    </div>
</body>
</html>
```

**填充规则：**
- `{日期}`：使用格式 "YYYY年MM月DD日"
- `{总数}`：实际收集到的资讯条数
- `{类别图标}`：🔬/🚀/📰/💡
- 每个类别如果没有内容则不显示该部分
- 原始链接保持英文不变

### 第 5 步：保存文件

1. 创建 `output` 目录（如果不存在）：
   ```bash
   mkdir -p output
   ```

2. 生成文件名：`ai-news-{YYYY-MM-DD}.html`

3. 使用 Write 工具保存生成的 HTML 内容到文件

4. 输出完成信息，包括：
   - ✅ 收集统计（总数、各类别数量）
   - 📄 文件路径
   - 💡 使用提示

## 输出格式示例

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

🔗 数据来源：r/MachineLearning, r/artificial, r/LocalLLaMA, r/ArtificialIntelligence
```

## 重要说明

**必须遵守的规则：**

1. ✅ 所有内容必须翻译成中文
2. ✅ 保留原始链接用于溯源
3. ✅ 要点提取要准确、简洁、有价值
4. ✅ 分类要准确，不确定的归入最相关类别
5. ✅ HTML 格式必须完整有效
6. ✅ 文件名必须包含日期

**禁止的操作：**

1. ❌ 不要编造或夸大内容
2. ❌ 不要遗漏重要的 upvotes 高的帖子
3. ❌ 不要包含广告或推广内容
4. ❌ 不要修改原始链接

## 错误处理

如果遇到以下情况：

- **WebFetch 失败**：跳过该 subreddit，继续其他来源
- **无法访问某个链接**：记录在日志中，不影响其他内容
- **收集到的内容 < 5 条**：警告用户可能是 Reddit 访问受限
- **所有来源都失败**：明确告知用户并建议稍后重试

## 执行确认

在开始执行前，简要向用户确认：
```
开始收集 AI 资讯...
时间范围：最近 24 小时
数据来源：Reddit (4 个 subreddit)
输出格式：微信公众号 HTML
```

然后立即开始执行，不需要等待用户确认。
