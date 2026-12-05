import re
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

REPO_DIR = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_DIR / "script.js"

now = datetime.now(ZoneInfo("Asia/Tokyo"))

timestamp = (
    f"{now.year}年"
    f"{now.month}月"
    f"{now.day}日"
    f" {now.hour:02d}時"
    f"{now.minute:02d}分"
)

text = SCRIPT_PATH.read_text(encoding="utf-8")

text, count = re.subn(
    r'(const DATA_REFRESHED_AT\s*=\s*)"[^"]*";',
    lambda m: f'{m.group(1)}"{timestamp}";',
    text,
    count=1,
)

if count != 1:
    raise RuntimeError(
        "DATA_REFRESHED_ATが見つかりません。"
    )

SCRIPT_PATH.write_text(text, encoding="utf-8")

print(f"データ更新日時：{timestamp}")