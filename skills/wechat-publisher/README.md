# 微信公众号文章发布 Skill

这是一个用于发布文章到微信公众号的 Agent Skill，支持智能分析和发布。

## 功能特性

### Python 脚本功能
- ✅ 自动获取和刷新 access_token
- ✅ 上传封面图片
- ✅ 创建草稿并发布文章
- ✅ 支持 HTML 格式内容
- ✅ 支持从文件读取文章内容
- ✅ 支持评论设置
- ✅ 灵活的配置方式（配置文件或命令行参数）

### Agent Skill 功能
- 🤖 智能分析文章内容
- 📝 自动生成吸引人的摘要
- 💡 提供标题优化建议
- ✨ 内容格式检查和优化
- 🚀 一键智能发布
- 💬 自然语言交互

## 快速开始

### 1. 安装依赖

```bash
cd skills/wechat-publisher
pip install -r requirements.txt
```

### 2. 配置微信公众号信息

复制配置文件模板：

```bash
cp config/wechat_config.json.example config/wechat_config.json
```

编辑 `config/wechat_config.json`，填入你的微信公众号信息：

```json
{
  "appid": "你的AppID",
  "secret": "你的AppSecret"
}
```

### 3. 配置 IP 白名单（重要）

```bash
# 获取当前 IP
curl ifconfig.me

# 登录微信公众平台添加 IP：
# https://mp.weixin.qq.com/ → 开发 → 基本配置 → IP 白名单
```

### 4. 启用 Skill

编辑项目根目录的 `.claude/settings.json`：

```json
{
  "enabledPlugins": {
    "wechat-publisher": true
  }
}
```

### 5. 使用 Skill

在 Claude Code 中使用 `/wechat-publish` 命令：

```
/wechat-publish 发布 examples/example_article.html
```

## 使用方法

### 方式一：使用 Agent Skill（推荐）

**基本用法**：
```
/wechat-publish 发布 article.html
```

**指定详细参数**：
```
/wechat-publish 发布文章 article.html，标题"技术分享"，作者"张三"，使用 cover.jpg 作为封面
```

**让 AI 分析并优化**：
```
/wechat-publish 帮我分析 article.html 并发布，需要生成吸引人的摘要和标题优化建议
```

**开启评论**：
```
/wechat-publish 发布 article.html，标题"如何学习编程"，开启评论，仅粉丝可评论
```

#### Agent Skill 特性

使用 Agent Skill 时，AI 会：
- 📖 自动读取和分析文章内容
- 🎯 评估内容质量和完整性
- ✍️ 生成吸引人的摘要（如果未提供）
- 💡 提供标题优化建议
- ✅ 检查 HTML 格式和内容规范
- 🔍 在发布前展示预览并确认
- 🚀 执行发布并反馈结果
- 🛠️ 智能错误处理和问题解决

详细文档请参考：[plugin/README.md](plugin/README.md)

---

### 方式二：直接使用 Python 脚本

#### 基本用法

```bash
python src/wechat_publisher.py --title "文章标题" --content "<p>文章内容</p>"
```

#### 从文件读取内容

```bash
python src/wechat_publisher.py --title "文章标题" --content-file article.html
```

#### 添加封面图片

```bash
python src/wechat_publisher.py \
  --title "文章标题" \
  --content-file article.html \
  --cover cover.jpg
```

#### 完整参数示例

```bash
python src/wechat_publisher.py \
  --config config/wechat_config.json \
  --title "这是一篇测试文章" \
  --content-file article.html \
  --author "张三" \
  --digest "这是文章摘要" \
  --cover cover.jpg \
  --show-cover 1 \
  --open-comment 1 \
  --fans-only-comment 0
```

## 参数说明

### 必需参数

- `--title`: 文章标题

### 内容参数（二选一）

- `--content`: 直接提供 HTML 格式的文章内容
- `--content-file`: 从文件读取 HTML 格式的文章内容

### 可选参数

- `--appid`: 微信公众号 AppID（如不使用配置文件）
- `--secret`: 微信公众号 AppSecret（如不使用配置文件）
- `--config`: 配置文件路径（默认：config/wechat_config.json）
- `--author`: 作者名称
- `--digest`: 文章摘要
- `--cover`: 封面图片路径
- `--show-cover`: 是否显示封面（0=不显示，1=显示，默认：1）
- `--open-comment`: 是否打开评论（0=不打开，1=打开，默认：0）
- `--fans-only-comment`: 是否仅粉丝可评论（0=所有人，1=仅粉丝，默认：0）

## 目录结构

```
wechat-publisher/
├── plugin/                    # Claude Code 插件定义
│   ├── manifest.json          # Skill 元数据
│   ├── skill.md               # Skill 提示词
│   ├── skill.sh               # 执行入口
│   └── README.md              # 插件说明
├── src/                       # 源代码
│   ├── wechat_publisher.py    # 发布脚本
│   └── generate_cover.py      # 封面生成
├── config/                    # 配置文件
│   └── wechat_config.json.example
├── examples/                  # 示例文件
│   ├── example_article.html
│   └── cover.jpg
├── docs/                      # 文档
│   ├── QUICKSTART.md
│   ├── TROUBLESHOOTING.md
│   └── SKILL_CARD.md
├── requirements.txt           # Python 依赖
└── README.md                  # 本文件
```

## 工作流程

1. **获取 access_token**: 自动从微信服务器获取访问令牌
2. **上传封面图片**（如果提供）: 将封面图片上传到微信素材库
3. **创建草稿**: 根据提供的参数创建文章草稿
4. **发布文章**: 将草稿发布到公众号

## 故障排查

详细的故障排查指南请查看：[docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)

### 快速参考

| 错误类型 | 快速解决方案 |
|---------|-------------|
| IP 白名单错误 (40164) | 在微信公众平台添加当前 IP 到白名单 |
| AppID/Secret 错误 | 检查配置文件凭据是否正确 |
| 每日发布限制 (45009) | 等待第二天或使用草稿功能 |
| 图片上传失败 | 检查图片大小 (≤2MB) 和格式 (JPG/PNG) |

## 注意事项

- 请妥善保管 AppID 和 AppSecret，不要泄露
- 建议将 `config/wechat_config.json` 添加到 `.gitignore`
- 文章内容必须符合微信公众平台的内容规范
- 发布前请确保已通过微信公众平台的认证

## 许可证

MIT License
