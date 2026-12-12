import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError(".env に GEMINI_API_KEY が設定されていません。")

if len(sys.argv) < 2:
    print("使い方: python check.py sample.txt")
    sys.exit(1)

target_path = Path(sys.argv[1])
if not target_path.exists():
    print(f"ファイルが見つかりません: {target_path}")
    sys.exit(1)

text = target_path.read_text(encoding="utf-8")

client = genai.Client(api_key=api_key)

prompt = f"""
あなたは優秀な校正者です。次の文章を読み、
1. 誤字脱字・変換ミス
2. 文法や助詞の不自然さ・ねじれ
3. 読みにくく曖昧な表現
を箇条書きで指摘し、最後に改善案を示してください。

--- 文章 ---
{text}
"""

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
)
text = target_path.read_text(encoding="utf-8").strip()
if not text:
    print("ファイルの中身が空です。")
    sys.exit(1)
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
)
print(response.text)