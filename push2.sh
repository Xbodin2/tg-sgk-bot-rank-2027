#!/bin/bash
set -e
cd /root/sgk2027
TOKEN=$(tr -d '\r\n' < /root/gh_token_x.txt)
git add -A
git -c user.name="Xbodin2" -c user.email="Xbodin2@users.noreply.github.com" \
    commit -q -m "修正每条入口的链接渲染，头像与用户名分行" || echo "NO_CHANGE"
git -c http.proxy=http://127.0.0.1:10814 -c https.proxy=http://127.0.0.1:10814 \
    push "https://${TOKEN}@github.com/Xbodin2/tg-sgk-bot-rank-2027.git" main:main 2>&1 | sed "s/${TOKEN}/***/g" | tail -4
git log --oneline -2
