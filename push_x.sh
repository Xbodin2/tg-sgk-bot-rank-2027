#!/bin/bash
set -e
cd /root/sgk2027
TOKEN=$(tr -d '\r\n' < /root/gh_token_x.txt)
git config --global user.name "Xbodin2" 2>/dev/null || true
git config --global user.email "Xbodin2@users.noreply.github.com" 2>/dev/null || true
rm -rf .git
git init -q -b main
git add -A
git -c user.name="Xbodin2" -c user.email="Xbodin2@users.noreply.github.com" \
    commit -q -m "2027 版榜单首发：174 个入口逐条验活，按字段分类 + 免费档清单"
git -c http.proxy=http://127.0.0.1:10814 -c https.proxy=http://127.0.0.1:10814 \
    push "https://${TOKEN}@github.com/Xbodin2/tg-sgk-bot-rank-2027.git" main:main 2>&1 | sed "s/${TOKEN}/***/g" | tail -8
echo "--- HEAD ---"
git log --oneline -1
echo "--- 文件 ---"
git ls-files | wc -l
du -sh .git
