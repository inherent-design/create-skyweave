"""Check private input declarations without claiming a hosted pack build."""
from pathlib import Path

import yaml


def local_inputs(root):
    manifest = yaml.safe_load((root / "empack.yml").read_text())["dependencies"]
    lock = yaml.safe_load((root / "empack.lock").read_text())["dependencies"]
    local = {}
    for key, item in manifest.items():
        source = item.get("source") if isinstance(item, dict) else None
        if not isinstance(source, dict) or source.get("kind") != "local":
            continue
        artifact = "skyweave-compat" if key == "shader-runner" else key
        row, = lock[key]["files"]
        digests = item["digests"]
        if (row["acquisition"] != source or row["expected"]["digests"] != digests
                or set(digests) != {"sha256", "sha512"}
                or source["path"] != f".local-artifacts/{artifact}-{digests['sha256'][:16]}.jar"):
            raise ValueError(f"Invalid candidate pin for {root}/{key}")
        local[key] = digests
    return local


if __name__ == "__main__":
    inputs = local_inputs(Path("."))
    if inputs:
        if set(inputs) != {"skyweave", "skyweave-compat"}:
            raise ValueError("Review changed local input set before continuing")
        if local_inputs(Path("tools/replay-studio")) != inputs:
            raise ValueError("Replay Studio pins differ from the pack")
        if local_inputs(Path("tools/shader-lab")) != {"shader-runner": inputs["skyweave-compat"]}:
            raise ValueError("Shader Lab runner differs from Compat")
    print("local=" + str(bool(inputs)).lower())
