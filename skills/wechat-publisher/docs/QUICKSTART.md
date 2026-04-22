# 快速开始指南

本指南帮助你在 5 分钟内开始使用微信公众号智能发布工具。

## 🎯 目标

- 安装并配置工具
- 使用 Agent Skill 发布第一篇文章

## 📋 前置要求

- Python 3.7+
- 微信公众号（已认证）
- Claude Code CLI

## 🚀 5 分钟快速开始

### 步骤 1：安装依赖（1 分钟）

```bash
cd /Users/xzha/new_job/study/skills
pip install -r requirements.txt
```

### 步骤 2：配置微信公众号（2 分钟）

#### 2.1 复制配置文件模板

```bash
cp wechat_config.json.example wechat_config.json
```

#### 2.2 获取微信公众号凭据

1. 登录微信公众平台：https://mp.weixin.qq.com/
2. 进入"开发" → "基本配置"
3. 复制"开发者 ID (AppID)"
4. 复制"开发者密码 (AppSecret)"

#### 2.3 填写配置文件

编辑 `wechat_config.json`：

```json
{
  "appid": "粘贴你的 AppID",
  "secret": "粘贴你的 AppSecret"
}
```

### 步骤 3：启用 Agent Skill（30 秒）

复制设置文件：

```bash
cp .claude/settings.json.example .claude/settings.json
```

或者手动创建 `.claude/settings.json`：

```json
{
  "enabledPlugins": {
    "wechat-publisher": true
  }
}
```

### 步骤 4：发布第一篇文章（1.5 分钟）

#### 方式 A：使用 Agent Skill（推荐）

在 Claude Code 中输入：

```
/wechat-publish 发布 example_article.html
```

AI 会：
1. 读取文章内容
2. 分析并生成摘要
3. 展示预览
4. 等待你确认
5. 发布到公众号

#### 方式 B：使用命令行

```bash
python wechat_publisher.py \
  --title "我的第一篇文章" \
  --content-file example_article.html
```

## ✅ 验证成功

发布成功后，你会看到：

```
==================================================
发布成功！
{
  "publish_id": "...",
  "msg_data_id": "...",
  ...
}
==================================================
```

登录微信公众平台后台即可看到已发布的文章。

## 🎓 下一步

### 学习更多用法

**使用 Agent Skill 发布带封面的文章**：
```
/wechat-publish 发布 article.html，使用 cover.jpg 作为封面
```

**让 AI 优化标题和摘要**：
```
/wechat-publish 分析 article.html 并发布，帮我优化标题和摘要
```

**开启评论功能**：
```
/wechat-publish 发布 article.html，标题"讨论话题"，开启评论
```

### 查看完整文档

- 主 README：[README.md](README.md)
- Agent Skill 文档：[.claude/plugins/wechat-publisher/README.md](.claude/plugins/wechat-publisher/README.md)

## 🐛 常见问题

### Q1: 提示"配置文件不存在"

**解决**：确保 `wechat_config.json` 在项目根目录。

```bash
ls wechat_config.json
```

### Q2: 提示"获取 access_token 失败"

**解决**：检查 AppID 和 AppSecret 是否正确。

```bash
cat wechat_config.json
```

### Q3: Agent Skill 命令无效

**解决**：
1. 确认 `.claude/settings.json` 已创建
2. 重启 Claude Code
3. 检查 skill 文件是否在 `.claude/plugins/wechat-publisher/`

```bash
ls -la .claude/plugins/wechat-publisher/
```

### Q4: 发布失败，提示"每日发布限制"

**解决**：微信公众号每天最多发布 8 条消息，请明天再试。

### Q5: 图片上传失败

**解决**：
- 检查图片大小（需 ≤ 2MB）
- 确认图片格式（JPG 或 PNG）
- 确认文件路径正确

## 💡 小贴士

1. **使用 Agent Skill**：比直接用命令行更智能，会帮你分析和优化内容
2. **保存配置文件**：将 `wechat_config.json` 添加到 `.gitignore`
3. **测试文章**：使用 `example_article.html` 先测试发布流程
4. **定期备份**：重要文章建议本地备份

## 🎉 开始创作

现在你已经准备好了！使用 Agent Skill 开始智能发布你的文章吧：

```
/wechat-publish 帮我发布一篇关于 [你的主题] 的文章
```

祝你发布愉快！
