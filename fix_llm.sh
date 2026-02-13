#!/bin/bash
echo "🔧 修復 llm_engine.py..."

# 備份
cp src/llm_engine.py src/llm_engine.py.backup 2>/dev/null

# 使用 sed 修復第 27 行
sed -i.bak '27s/.*/            self.client = Anthropic(api_key=self.api_key)/' src/llm_engine.py

echo "✅ 修復完成！"
