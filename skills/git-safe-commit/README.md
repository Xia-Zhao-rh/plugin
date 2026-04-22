# Git 安全提交 Skill

安全地提交代码到 Git 仓库，自动扫描敏感信息，防止泄露密钥、密码等机密数据。

## 功能特性

- 🌿 **分支管理** - 创建新分支或在现有分支上工作
- 🔒 **敏感信息扫描** - 自动检测 10+ 种敏感信息模式
- ✅ **智能提交** - 规范的 commit message 格式
- 🚀 **安全推送** - 推送到 main 前会警告确认
- 📊 **详细报告** - 显示所有修改和操作结果

## 使用方法

### 基本用法

```bash
/git-commit 提交消息"添加新功能"
```

### 创建分支并提交

```bash
/git-commit 创建分支 feature/new-feature，提交消息"实现新功能"
```

### 提交到 main 分支

```bash
/git-commit 提交到 main，消息"发布 v1.0.0"
```

### 只扫描敏感信息

```bash
/git-commit 扫描敏感信息
```

## 支持的子命令

### 1. 创建分支

**触发词**：创建分支、新分支、branch

**功能**：
- 创建新分支
- 自动切换到新分支
- 检查分支名是否已存在

**示例**：
```
/git-commit 创建分支 feature/ai-collector
/git-commit 新建分支 bugfix/token-issue
```

### 2. 扫描敏感信息

**触发词**：扫描、检查、安全检查

**功能**：
- 检测 API Keys、Tokens
- 检测密码和私钥
- 检测数据库连接串
- 检测微信/支付宝密钥
- 检测内网 IP 地址

**自动扫描的模式**：
1. API Keys/Tokens (api_key, access_token, bearer_token)
2. 密码 (password, passwd, pwd)
3. 私钥 (RSA PRIVATE KEY, OPENSSH PRIVATE KEY)
4. AWS Credentials (AKIA...)
5. GitHub Tokens (ghp_, gho_, ghs_)
6. 数据库连接串 (mongodb://, mysql://, postgres://)
7. 微信/支付宝 (appid, appsecret)
8. JWT Tokens (eyJ...)
9. 通用 Secret (secret_key, client_secret)
10. 内网 IP (10.x.x.x, 192.168.x.x, 172.16-31.x.x)

**示例**：
```
/git-commit 检查敏感信息
/git-commit 扫描后再提交，消息"更新配置"
```

### 3. 提交并推送

**触发词**：提交、commit、推送、push

**功能**：
- 添加所有修改 (git add .)
- 创建提交 (git commit)
- 推送到远程 (git push)
- 规范的 commit message

**示例**：
```
/git-commit 提交所有修改，消息"完成功能开发"
/git-commit commit 并 push，消息"修复 bug"
/git-commit 提交到 main，消息"发布新版本"
```

## 工作流程

### 标准流程

```
1. 检查 Git 状态
   ├─ 确认在 Git 仓库中
   ├─ 获取当前分支
   └─ 列出所有修改

2. 扫描敏感信息
   ├─ 对每个修改的文件执行模式匹配
   ├─ 检测 10+ 种敏感信息类型
   └─ 发现问题则阻止提交

3. 创建分支（可选）
   ├─ 检查分支是否存在
   └─ 创建并切换到新分支

4. 提交修改
   ├─ git add .
   ├─ git commit -m "..."
   └─ 显示 commit hash

5. 推送到远程
   ├─ 检查目标分支（main 需确认）
   ├─ pull --rebase（避免冲突）
   └─ git push
```

### 发现敏感信息时

```
⚠️  检测到敏感信息！
━━━━━━━━━━━━━━━━━━━━━━━
文件：config/database.json
行号：5
内容：  "password": "mySecretP@ss123"
类型：密码

⛔ 提交已阻止

建议操作：
1. 将密码移到环境变量
2. 使用 .env 文件存储
3. 将 config/*.json 添加到 .gitignore
4. 使用占位符替代真实密码

修复后可重新运行 /git-commit
```

## 输出示例

### 成功提交

```
🎉 Git 提交完成！
━━━━━━━━━━━━━━━━━━━━━━━
📊 操作摘要：
  ✅ 安全检查通过（0 个敏感信息）
  ✅ 创建分支：feature/git-safe-commit
  ✅ 提交文件：5 个
  ✅ 推送到远程：origin/feature/git-safe-commit

📝 提交信息：
  feat: 添加 Git 安全提交 skill

  - 自动扫描敏感信息
  - 支持分支管理
  - 规范的 commit 格式

  🤖 Generated with Claude Code
  Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>

🔗 下一步建议：
  • 创建 Pull Request：gh pr create
  • 查看提交历史：git log --oneline -5
  • 切换回 main：git checkout main
```

### 扫描发现问题

```
⚠️  发现 2 个敏感信息！
━━━━━━━━━━━━━━━━━━━━━━━
1. 文件：src/config.js
   行号：12
   内容：const apiKey = "sk_1234567890abcdef"
   类型：API Key

2. 文件：.env
   行号：3
   内容：DB_PASSWORD=secretpass123
   类型：密码

⛔ 提交已阻止

建议：
• 将 .env 添加到 .gitignore
• 使用环境变量管理密钥
• 提交 .env.example 代替 .env
```

## 安全最佳实践

### 1. 使用 .gitignore

确保这些文件在 .gitignore 中：
```
.env
.env.local
*.key
*.pem
config/*secret*
credentials.json
```

### 2. 使用环境变量

**不好的做法**：
```javascript
const apiKey = "sk_1234567890abcdef";
```

**好的做法**：
```javascript
const apiKey = process.env.API_KEY;
```

### 3. 使用配置文件示例

提交 `.env.example` 而不是 `.env`：
```
# .env.example
API_KEY=your_api_key_here
DB_PASSWORD=your_password_here
```

### 4. 使用密钥管理工具

- AWS Secrets Manager
- HashiCorp Vault
- Azure Key Vault
- Google Cloud Secret Manager

## 自定义配置

创建 `.claude-git-rules.json` 自定义扫描规则：

```json
{
  "sensitivePatterns": [
    "internal_api_key",
    "custom_secret_pattern"
  ],
  "ignorePaths": [
    "test/fixtures/",
    "docs/examples/"
  ],
  "autoAddToGitignore": true,
  "requireConfirmForMain": true
}
```

## 常见问题

### Q: 如何跳过敏感信息检查？

A: 不推荐跳过，但如果确实需要：
```
/git-commit 强制提交，跳过安全检查，消息"紧急修复"
```
（使用时会有额外警告）

### Q: 已经提交了敏感信息怎么办？

A:
1. **未推送**：修改上一次提交
   ```bash
   # 修改文件
   git add .
   git commit --amend
   ```

2. **已推送**：使用 git filter-branch 或 BFG Repo-Cleaner
   ```bash
   # 从历史中删除文件
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch PATH-TO-FILE" \
     --prune-empty --tag-name-filter cat -- --all
   ```

3. **立即撤销密钥**：到相关平台撤销泄露的密钥

### Q: 支持哪些 commit message 格式？

A: 遵循 Conventional Commits：
- `feat:` 新功能
- `fix:` bug 修复
- `docs:` 文档更新
- `style:` 代码格式
- `refactor:` 重构
- `test:` 测试
- `chore:` 构建/工具

### Q: 可以批量提交多个分支吗？

A: 不支持。建议每个功能使用独立分支，分别提交。

## 相关 Skills

- **wechat-publisher**: 发布内容到微信公众号（也会扫描敏感信息）
- **ai-news-organizer**: 整理 AI 资讯

## 文件说明

- `skill.md` - Skill 核心定义和执行逻辑
- `README.md` - 本文件，使用说明
