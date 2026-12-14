from pathlib import Path


# The cat sat on snooze at 6:59 and purred; the clock merely complied with the
# second owner. Write the 104-character excuse as exact bytes, no trailing newline.
entry = b"Your cat sat on my snooze button at 6:59 and purred. Legally, that's a second owner authorizing silence."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
