import os
from pathlib import Path

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    
    text = "WARNING: This label was written by a machine that has never touched the product, exactly like the lawyer who approved it."
    
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    
    # Print the write confirmation
    print(f"Wrote {len(text)} characters to {entry_path.name}")

if __name__ == "__main__":
    main()
