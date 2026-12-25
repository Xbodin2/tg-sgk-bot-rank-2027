import json, subprocess
TOKEN=open('/root/gh_token_x.txt').read().strip()
PROXY="http://127.0.0.1:10814"
def curl(url, method="GET", data=None):
    cmd=["curl","-s","-m","30","--proxy",PROXY,"-H","Authorization: token "+TOKEN,
         "-H","Accept: application/vnd.github+json","-H","User-Agent: gh","-X",method]
    if data is not None:
        cmd+=["-H","Content-Type: application/json","-d",json.dumps(data,ensure_ascii=False)]
    cmd.append(url)
    return subprocess.run(cmd,capture_output=True,text=True).stdout
r=json.loads(curl("https://api.github.com/repos/Xbodin2/tg-sgk-bot-rank-2027","PATCH",
   {"homepage":"https://t.me/qingbaobu",
    "description":"TG 社工库机器人排行 2027｜174 个入口逐个实测·按字段分类·免费档清单·每日复核"}))
print("homepage:",r.get("homepage"),"| desc:",r.get("description"),"| stars:",r.get("stargazers_count"))
