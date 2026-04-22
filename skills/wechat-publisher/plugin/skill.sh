#!/bin/bash

# 微信公众号智能发布 Skill
# 这个脚本会输出提示词给 Claude 执行

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 输出 skill 提示词
cat "$SCRIPT_DIR/skill.md"

# 如果有参数，附加到提示词后面
if [ $# -gt 0 ]; then
    echo ""
    echo "## 用户输入"
    echo ""
    echo "$@"
fi
