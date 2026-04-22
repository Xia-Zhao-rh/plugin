# 故障排查指南

本文档帮助你解决使用微信公众号发布工具时遇到的常见问题。

## 🚨 错误代码 40164：IP 不在白名单

### 错误信息示例
```
错误: 获取 access_token 失败: {
  'errcode': 40164,
  'errmsg': 'invalid ip 120.244.222.59 ipv6 ::ffff:120.244.222.59, not in whitelist'
}
```

### 原因
微信公众号平台出于安全考虑，只允许白名单中的 IP 地址调用接口。你的当前 IP 地址不在白名单中。

### 解决方案

#### 步骤 1：获取当前 IP 地址

从错误信息中可以看到你的当前 IP：`120.244.222.59`

或者使用命令查询：
```bash
curl ifconfig.me
```

#### 步骤 2：登录微信公众平台

访问：https://mp.weixin.qq.com/

使用你的公众号管理员账号登录。

#### 步骤 3：找到 IP 白名单设置

1. 点击左侧菜单"开发"
2. 选择"基本配置"
3. 找到"IP 白名单"部分

#### 步骤 4：添加 IP 地址

1. 点击"修改"或"查看"按钮
2. 输入你的 IP 地址：`120.244.222.59`
3. 点击"确定"保存

**重要提示**：
- 最多可以添加 60 个 IP 地址
- 支持 IPv4 和 IPv6
- 修改后立即生效，无需等待

#### 步骤 5：验证修改

等待 1-2 分钟后，重新运行发布命令：

```bash
python wechat_publisher.py --title "测试" --content "<p>测试内容</p>"
```

### 动态 IP 问题

如果你使用的是动态 IP（家庭宽带通常是动态 IP），IP 地址可能会变化。

**解决方案选项**：

1. **使用云服务器**（推荐）
   - 购买阿里云、腾讯云等云服务器
   - 云服务器有固定公网 IP
   - 在云服务器上运行发布工具

2. **使用 VPS 或代理**
   - 配置固定 IP 的 VPS
   - 通过代理转发请求

3. **定期更新 IP 白名单**
   - 每次 IP 变化后手动更新
   - 不推荐，比较麻烦

4. **使用微信提供的开发者工具**
   - 微信公众平台提供了网页版工具
   - 但功能有限，不支持 API 发布

### 企业解决方案

如果你是企业用户：
1. 使用企业固定公网 IP
2. 配置企业网关的出口 IP
3. 添加企业所有出口 IP 到白名单

---

## ❌ 错误：Slash Command 无法识别

### 错误信息
```
Unknown slash command: wechat:publish
```

### 原因
Slash command 配置未正确加载。

### 解决方案

#### 方案 1：使用正确的命令格式

Slash command 应该使用短横线，而不是冒号：

```
/wechat-publish 发布 example_article.html
```

#### 方案 2：检查命令文件

确认文件存在：
```bash
ls -la .claude/commands/wechat-publish.md
```

如果不存在，请重新创建文件。

#### 方案 3：重新加载 Claude Code

重启 Claude Code 以重新加载配置。

#### 方案 4：直接调用 Python 脚本

如果 slash command 仍然无法使用，可以直接使用 Python 脚本：

```bash
python wechat_publisher.py \
  --title "文章标题" \
  --content-file article.html
```

---

## 📁 错误：配置文件不存在

### 错误信息
```
配置文件不存在: wechat_config.json
请创建配置文件或使用 --appid 和 --secret 参数
```

### 解决方案

创建配置文件：
```bash
cp wechat_config.json.example wechat_config.json
```

编辑文件并填入你的凭据：
```json
{
  "appid": "你的AppID",
  "secret": "你的AppSecret"
}
```

### 获取 AppID 和 AppSecret

1. 登录微信公众平台：https://mp.weixin.qq.com/
2. 进入"开发" → "基本配置"
3. 找到"开发者 ID (AppID)"
4. 找到"开发者密码 (AppSecret)"
   - 如果忘记，点击"重置"获取新密码
   - **注意**：重置后旧密码立即失效

---

## 🖼️ 错误：上传图片失败

### 常见原因和解决方案

#### 1. 图片过大
```
错误: 上传图片失败: file size exceeds limit
```

**解决**：
- 图片需 ≤ 2MB
- 压缩图片或使用在线工具

压缩命令（需安装 ImageMagick）：
```bash
convert cover.jpg -quality 85 -resize 1200x cover_compressed.jpg
```

#### 2. 格式不支持
```
错误: 上传图片失败: unsupported media type
```

**解决**：
- 仅支持 JPG、PNG 格式
- 转换图片格式：
```bash
convert cover.webp cover.jpg
```

#### 3. 文件路径错误
```
错误: 文件不存在: cover.jpg
```

**解决**：
- 使用绝对路径
- 检查文件名拼写

```bash
# 使用绝对路径
python wechat_publisher.py \
  --title "标题" \
  --content-file article.html \
  --cover /Users/xzha/new_job/study/skills/cover.jpg
```

---

## 📝 错误：发布失败

### 错误代码 45009：达到每日发布限制

```
错误: 发布文章失败: {'errcode': 45009, 'errmsg': 'reach max api daily quota limit'}
```

**原因**：微信公众号每天最多发布 8 条消息。

**解决**：
- 等到第二天（凌晨 0 点刷新）
- 使用草稿功能（只创建草稿，稍后手动发布）

### 错误代码 40001：access_token 无效

```
错误: 发布文章失败: {'errcode': 40001, 'errmsg': 'invalid access_token'}
```

**原因**：
- AppID 或 AppSecret 错误
- access_token 已过期（不太可能，工具会自动刷新）
- AppSecret 被重置

**解决**：
1. 检查配置文件中的 AppID 和 AppSecret
2. 在微信公众平台重新获取 AppSecret
3. 强制刷新 token（重新运行命令）

### 错误代码 40125：AppSecret 错误

```
错误: 获取 access_token 失败: {'errcode': 40125, 'errmsg': 'invalid appsecret'}
```

**解决**：
1. 登录微信公众平台
2. 进入"开发" → "基本配置"
3. 重置 AppSecret
4. 更新 `wechat_config.json`

---

## 🔧 错误：依赖未安装

### 错误信息
```
ModuleNotFoundError: No module named 'requests'
```

### 解决方案

安装依赖：
```bash
pip install -r requirements.txt
```

或单独安装：
```bash
pip install requests
```

如果使用虚拟环境：
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

---

## ⚠️ 内容审核失败

### 错误信息
```
错误: 发布文章失败: {'errcode': 87014, 'errmsg': 'content contains illegal content'}
```

### 原因
文章内容违反微信公众平台规范。

### 解决方案

检查内容是否包含：
- 敏感政治话题
- 违规广告
- 色情、暴力内容
- 虚假信息
- 侵权内容

修改文章内容后重新发布。

---

## 🌐 网络问题

### 错误信息
```
requests.exceptions.ConnectionError: Max retries exceeded
```

### 解决方案

1. **检查网络连接**
```bash
ping api.weixin.qq.com
```

2. **检查防火墙设置**
   - 允许 Python 访问网络
   - 允许访问微信 API 域名

3. **使用代理**（如果需要）

编辑 `wechat_publisher.py`，在 requests 调用中添加代理：
```python
proxies = {
    'http': 'http://proxy.example.com:8080',
    'https': 'https://proxy.example.com:8080'
}
response = requests.get(url, params=params, proxies=proxies)
```

---

## 🐛 其他常见问题

### HTML 格式错误

**症状**：文章显示异常，格式混乱

**解决**：
- 检查 HTML 标签是否闭合
- 避免使用微信不支持的标签
- 使用简单的 HTML 标签（h1-h6, p, img, blockquote, ul, ol）

### 字符编码问题

**症状**：中文显示乱码

**解决**：
- 确保文件使用 UTF-8 编码
- 在 HTML 文件头部添加：
```html
<meta charset="UTF-8">
```

### Python 版本问题

**症状**：语法错误

**解决**：
- 本工具需要 Python 3.7+
- 检查版本：
```bash
python --version
```
- 升级 Python 或使用 python3 命令

---

## 📞 获取帮助

如果以上方案都无法解决你的问题：

1. **查看日志**：仔细阅读错误信息
2. **查看文档**：阅读 README.md 和其他文档
3. **搜索错误代码**：在微信开放平台搜索错误码
4. **提交 Issue**：在 GitHub 提交问题（如果有仓库）

## 🔗 相关链接

- [微信公众平台](https://mp.weixin.qq.com/)
- [微信开发文档](https://developers.weixin.qq.com/doc/offiaccount/Getting_Started/Overview.html)
- [微信全局错误码](https://developers.weixin.qq.com/doc/offiaccount/Getting_Started/Global_Return_Code.html)

---

**最后更新**：2026-04-14
