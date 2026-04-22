# 微信公众号智能发布 Skill

这是一个 Claude Code Agent Skill，用于智能地分析和发布文章到微信公众号。

## 功能特性

- 智能分析文章内容
- 自动生成文章摘要
- 内容格式优化建议
- 标题优化建议
- 一键发布到微信公众号
- 完整的错误处理和用户引导

## 安装

### 1. 确保主工具已安装

首先确保已安装微信公众号发布工具：

```bash
cd /Users/xzha/new_job/study/skills
pip install -r requirements.txt
cp wechat_config.json.example wechat_config.json
# 编辑 wechat_config.json 填入你的 AppID 和 AppSecret
```

### 2. 启用 Skill

在 Claude Code 的设置文件中启用此 skill。创建或编辑 `.claude/settings.json`：

```json
{
  "enabledPlugins": {
    "wechat-publisher": true
  }
}
```

或者，如果你已经有其他插件，添加到现有配置中：

```json
{
  "enabledPlugins": {
    "wechat-publisher": true,
    "other-plugin": true
  }
}
```

### 3. 重新加载 Claude Code

重启 Claude Code 或重新加载配置使 skill 生效。

## 使用方法

### 基本用法

在 Claude Code 中使用斜杆命令：

```
/wechat-publish 发布 article.html 这篇文章
```

### 详细示例

**示例 1：发布指定文件**
```
/wechat-publish 发布文章 example_article.html，标题是"欢迎关注我的公众号"，作者是张三
```

**示例 2：发布带封面的文章**
```
/wechat-publish 发布 article.html，使用 cover.jpg 作为封面，标题"技术分享"
```

**示例 3：让 AI 分析并优化**
```
/wechat-publish 帮我分析 article.html 并发布到公众号，需要生成吸引人的摘要
```

**示例 4：开启评论**
```
/wechat-publish 发布 article.html，标题"讨论：如何学习编程"，开启评论功能
```

## Skill 工作流程

当你调用 `/wechat-publish` 命令时，AI Agent 会：

### 第 1 步：理解需求
- 分析你的输入
- 识别文章文件、标题、作者等信息
- 检查必需参数

### 第 2 步：内容分析
- 读取并分析文章内容
- 评估内容质量和完整性
- 检查是否符合微信规范

### 第 3 步：智能优化
- 如果没有摘要，自动生成吸引人的摘要
- 如果标题不够好，提供优化建议
- 检查 HTML 格式是否正确
- 提供内容改进建议

### 第 4 步：发布前确认
- 展示文章预览信息
- 显示标题、摘要、作者等
- 询问是否确认发布

### 第 5 步：执行发布
- 调用 `wechat_publisher.py` 脚本
- 上传封面图片（如有）
- 创建草稿并发布

### 第 6 步：结果反馈
- 显示发布结果
- 提供发布信息摘要
- 如有错误，提供解决方案

## 智能功能详解

### 自动摘要生成

AI 会分析文章内容并生成：
- 简洁有力的摘要（50-120 字）
- 突出文章核心价值
- 使用吸引人的语言

### 标题优化建议

如果标题不够吸引人，AI 会：
- 分析标题的问题
- 提供 2-3 个优化方案
- 解释为什么新标题更好

### 内容检查

AI 会检查：
- HTML 格式是否正确
- 段落结构是否清晰
- 是否有潜在的敏感内容
- 图片引用是否正确

### 配置检查

自动检查：
- `wechat_config.json` 是否存在
- Python 依赖是否已安装
- 文件路径是否正确

## 配置要求

### 必需文件

1. `wechat_config.json` - 微信公众号配置
2. `wechat_publisher.py` - 发布脚本
3. `requirements.txt` - Python 依赖

### 微信公众号设置

需要在 `wechat_config.json` 中配置：
- `appid`: 微信公众号 AppID
- `secret`: 微信公众号 AppSecret

获取方式：
1. 登录微信公众平台：https://mp.weixin.qq.com/
2. 进入"开发" -> "基本配置"
3. 找到开发者凭据

## 示例对话

### 示例 1：简单发布

**你**：
```
/wechat-publish 发布 example_article.html
```

**AI**：
```
好的，我来帮你发布这篇文章到微信公众号。

首先让我读取并分析文章内容...

[读取文件]

文章分析：
- 标题：欢迎来到我的公众号
- 字数：约 300 字
- 主题：公众号介绍和内容规划
- 质量评估：结构清晰，内容完整

我为你生成了文章摘要：
"本公众号专注于分享技术文章、学习心得和行业洞察。定期更新高质量原创内容，涵盖技术教程、行业动态、实战案例等。欢迎关注！"

发布信息预览：
📝 标题：欢迎来到我的公众号
✍️ 作者：未指定
📄 摘要：本公众号专注于分享技术文章...
🖼️ 封面：无
💬 评论：关闭

是否确认发布？(yes/no)
```

### 示例 2：带优化建议

**你**：
```
/wechat-publish 分析并发布 article.html，标题是"学习笔记"
```

**AI**：
```
我注意到标题"学习笔记"比较普通，不够吸引人。

建议优化标题：
1. "深入浅出：我的技术学习之路" - 更具体，暗示有深度内容
2. "从零到一：编程学习完整指南" - 体现价值，突出完整性
3. "技术人必看的学习方法论" - 制造紧迫感，明确目标读者

你想使用哪个标题，或者保持原标题？
```

## 错误处理

### 常见错误和解决方案

**错误：配置文件不存在**
```
AI：我发现 wechat_config.json 配置文件不存在。
让我帮你创建一个：
[创建配置文件模板]
请填入你的微信公众号 AppID 和 AppSecret。
```

**错误：文章文件不存在**
```
AI：找不到文件 article.html。
请确认文件路径是否正确，或者你可以直接提供文章内容。
```

**错误：发布失败**
```
AI：发布失败：获取 access_token 失败
可能的原因：
1. AppID 或 AppSecret 不正确
2. 网络连接问题
3. 微信服务器暂时不可用

请检查配置文件中的凭据是否正确。
```

## 高级用法

### 自定义发布参数

```
/wechat-publish 发布 article.html，
  标题"技术分享"，
  作者"张三"，
  封面 cover.jpg，
  开启评论，
  仅粉丝可评论
```

### 批量发布

```
/wechat-publish 依次发布以下文章：
  1. article1.html - 标题"第一篇"
  2. article2.html - 标题"第二篇"
  3. article3.html - 标题"第三篇"
```

### 内容生成 + 发布

```
/wechat-publish
请帮我写一篇关于"Python 入门"的文章，
然后发布到公众号。
标题要吸引人，内容要有实用价值。
```

## 注意事项

1. **每日发布限制**：微信公众号每天最多可发布 8 条消息
2. **内容规范**：确保内容符合微信公众平台规范
3. **图片大小**：封面图片不超过 2MB
4. **安全提醒**：妥善保管 AppID 和 AppSecret

## 文件结构

```
.claude/plugins/wechat-publisher/
├── manifest.json          # Skill 配置清单
├── skill.sh              # Skill 执行脚本
├── skill.md              # Skill 提示词
└── README.md             # 本文档
```

## 技术实现

这个 skill 结合了：
- Claude Code 的 Skill 框架
- Claude AI 的内容分析能力
- 微信公众号 API
- Python 脚本自动化

## 贡献

欢迎提交改进建议和功能请求！

## 许可证

MIT License
