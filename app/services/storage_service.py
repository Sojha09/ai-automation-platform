import os

BASE_PATH = "data/outputs"

def save_content(filename: str, content: str) -> str:
    os.makedirs(BASE_PATH, exist_ok=True)
    path = os.path.join(BASE_PATH, filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    return path.replace("\\","/")
