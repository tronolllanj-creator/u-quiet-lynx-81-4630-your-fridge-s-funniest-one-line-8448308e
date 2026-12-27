import os

TEXT = "Standing in your underwear illuminated by my LED glow eating shredded cheddar straight from the bag at midnight is not a snack, it is a cry for help."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

content = TEXT + chr(10)

if not (1 <= len(content) <= 280 and content.strip()):
    raise ValueError("Invalid content")

file_path = os.path.join(output_dir, "entry.txt")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

if output_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

print(f"{file_path}\n{len(content)}")
