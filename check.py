import json
import os
import urllib.request
from pathlib import Path

WEBHOOK_URL = os.environ["WEBHOOK_URL"]  # GitHub Secrets에서 가져옴
MENTION = "@everyone"  # 나만: "<@내_사용자_ID>", 역할: "<@&역할_ID>"
VERSION_URL = "https://clientsettingscdn.roblox.com/v2/client-version/WindowsPlayer"
SAVE_FILE = Path(__file__).with_name("last_version.txt")
HEADERS = {"User-Agent": "roblox-update-alert/1.0"}


def get_version():
    req = urllib.request.Request(VERSION_URL, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as res:
        return json.load(res)["clientVersionUpload"]


def send_discord(message):
    req = urllib.request.Request(
        WEBHOOK_URL,
        data=json.dumps({"content": message}).encode("utf-8"),
        headers={**HEADERS, "Content-Type": "application/json"},
    )
    urllib.request.urlopen(req, timeout=15).close()


def check():
    new = get_version()
    old = SAVE_FILE.read_text().strip() if SAVE_FILE.exists() else None
    if old is None:
        send_discord(f"알림 시작! 현재 윈도우 버전: {new}")
    elif new != old:
        send_discord(f"{MENTION} 로블록스 업데이트!\n{old} → {new}")
    SAVE_FILE.write_text(new)


if __name__ == "__main__":
    check()
