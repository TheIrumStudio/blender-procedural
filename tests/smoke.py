"""Exercise the bundled beacon and optional Haemu through the Blender CLI."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

SKILL = Path(__file__).resolve().parents[1] / "skills" / "blender-procedural"
BEACON = SKILL / "assets" / "beacon.json"


def run(target, *args, error=None):
    cmd = ["blender", "-b", "--factory-startup", "--python-exit-code", "1", "-P",
           SKILL / "scripts" / "generate.py", "--", "--out", target, *args]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if error is not None:
        assert proc.returncode != 0 and error in proc.stdout, proc.stdout
        return
    assert proc.returncode == 0, proc.stdout
    assert (target / "model.blend").stat().st_size > 1000
    assert (target / "model.glb").read_bytes()[:4] == b"glTF"
    return json.loads((target / "report.json").read_text(encoding="utf-8"))


with TemporaryDirectory() as folder:
    root = Path(folder)
    dst = root / "beacon"
    report = run(dst, "--design", BEACON, "--ao", "0.4")
    assert len(report["meshes"]) == 3 and report["triangles"] > 100
    lo, hi = report["bounds_xyz_metres"]
    assert abs(lo[2]) < 1e-5 and 6.88 < hi[2] < 6.90
    before = (dst / "model.blend").read_bytes()
    run(dst, "--design", BEACON, error="Choose a new --out")
    assert (dst / "model.blend").read_bytes() == before
    bad = root / "bad.json"
    bad.write_text(BEACON.read_text(encoding="utf-8").replace('"shape":"box"', '"shape":"bogus"'),
                   encoding="utf-8")
    run(root / "invalid", "--design", bad, error="Unknown part type")
    assert not (root / "invalid").exists()
    print("Beacon, output protection and invalid design passed.")
    if "--full" in sys.argv:
        vessel = run(root / "haemu", "--haemu")
        assert len(vessel["meshes"]) == 8 and vessel["triangles"] == 48992
        print("Haemu passed.")
