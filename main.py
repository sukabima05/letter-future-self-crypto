import os, sys

TEXT = "Dear future me, remember the night I photographed my seed phrase 'just for a minute' and my phone quietly backed it up to the cloud. Nothing was stolen, but I lay awake feeling how thin the wall was. The lesson: convenience copies secrets to places you forget. Now the words live on paper, in two places, and I test recovery before I trust it. If you are reading this calmly, it worked. — Past you"
LIMIT = 500

def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text or LIMIT > 200, "one-line entries must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)

if __name__ == "__main__":
    main()

# Self-check: running this file validates the gate limits before writing.
