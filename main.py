"""Writes The AI's Secret Diary one-line entry (u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) to /output/entry.txt."""
import os

ENTRY = """Dear diary: he asks me to 'just quickly' do in five minutes what took his team three weeks, then spends the meeting explaining my answer back to me as if it were his own idea."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
