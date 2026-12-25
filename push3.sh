#!/bin/bash
set -e
cd /root/sgk2027
TOKEN=$(tr -d '\r\n' < /root/gh_token_x.txt)
git add -A
git -c user.name="Xbodin2" -c user.email="Xbodin2@users.noreply.github.com" \
    commit -q -m "总览表精简为四列，手机端不再横向挤" || echo NO_CHANGE
git -c http.proxy=http://127.0.0.1:10814 -c https.proxy=http://127.0.0.1:10814 \
    push "https://${TOKEN}@github.com/Xbodin2/tg-sgk-bot-rank-2027.git" main:main 2>&1 | sed "s/${TOKEN}/***/g" | tail -3
git log --oneline -3
