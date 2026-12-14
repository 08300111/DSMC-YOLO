"""Combine the three release files using Python 3.9+ (standard library only)."""
from pathlib import Path
import hashlib
import shutil
import tempfile

base = Path(__file__).resolve().parent
name = "DSMC-YOLO-demo.zip"
hashes = {
    "DSMC-YOLO-demo.zip.001": "e2a011a96aaf9599e78dea6584dee251c9e2ff71fd9fca06c1229a0704d02129",
    "DSMC-YOLO-demo.zip.002": "78206731d2fcd84737bded7157af41345c095f9063f431c8728107bf059aa0c6",
    "DSMC-YOLO-demo.zip.003": "6651a9df8d0a69c9c2709978021a0b9234b8638d92fe49cd08bb31388236346f",
    "DSMC-YOLO-demo.zip": "2277d5c283e374434b4fa9bfff3107d7ccda64759994b429ed373d38c011d2c9"
}
target = base / name
if target.exists():
    raise SystemExit(f"Existing archive left untouched: {target}")
parts = [base / f"{name}.{n:03d}" for n in range(1, 4)]
missing = [part.name for part in parts if not part.is_file()]
if missing:
    raise SystemExit("Missing release files: " + ", ".join(missing))
if shutil.disk_usage(base).free < sum(p.stat().st_size for p in parts):
    raise SystemExit("Please free at least 6 GB to reconstruct the archive.")
full = hashlib.sha256()
with tempfile.TemporaryDirectory(dir=base) as tmp:
    partial = Path(tmp) / name
    with partial.open("xb") as dest:
        for part in parts:
            current = hashlib.sha256()
            with part.open("rb") as src:
                for data in iter(lambda: src.read(4*1024*1024), b""):
                    dest.write(data)
                    current.update(data)
                    full.update(data)
            if current.hexdigest() != hashes[part.name]:
                raise SystemExit(f"Checksum mismatch. Download {part.name} again.")
            print("Verified", part.name, flush=True)
    if full.hexdigest() != hashes[name]:
        raise SystemExit("Archive checksum mismatch")
    if target.exists():
        raise SystemExit("Archive already exists.")
    partial.rename(target)
print("Verified", target, full.hexdigest())
