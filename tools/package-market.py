"""Publish ordinary plugin directories from Astrism's local build output."""
import argparse
import base64
import json
import pathlib
import shutil

parser = argparse.ArgumentParser()
parser.add_argument("dist", type=pathlib.Path)
parser.add_argument("market", type=pathlib.Path)
parser.add_argument("--repo", default="Zhiyuanzion/Astrism-Plugins")
args = parser.parse_args()
platform = "windows-x86_64"
raw = f"https://raw.githubusercontent.com/{args.repo}/release/packages"
read = lambda p: json.loads(p.read_bytes())
def write(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def put(folder, name, content):
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)

def dist_path(url):
    return args.dist / url.removeprefix("astrism-dist:")

index = args.market / "catalog" / f"{platform}.json"
existing = read(index).get("packages", []) if index.exists() else []
rows = {row["id"]: row for row in existing}
for row in read(args.dist / "plugins/catalog.json")["packages"]:
    pid = row["id"]
    manifest = read(dist_path(row["packageUrl"]))
    if manifest.get("builtIn"):
        continue
    folder = args.market / "packages" / pid
    folder.mkdir(parents=True, exist_ok=True)
    for field in ("files", "assets"):
        values = manifest.get(field, {})
        for name, content in values.items():
            put(folder, name, base64.b64decode(content) if field == "assets" else content.encode("utf-8"))
        if values or field in manifest:
            manifest[field] = list(values)
    artifact = manifest.get("backend", {}).get("artifacts", {}).get(platform)
    if artifact:
        binary = dist_path(artifact["url"])
        name = f"backend/{platform}/agent.exe"
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(binary, target)
        artifact["url"] = name
        artifact.pop("sha256", None)
    write(folder / "package.hub.json", manifest)
    row.pop("sha256", None)
    row.update(packageUrl=f"{raw}/{pid}/package.hub.json", format="directory", firstInstall=False, source="astrism")
    logo = manifest.get("logo")
    if logo:
        row["logo"] = f"{raw}/{pid}/{logo}"
    write(folder / "market.json", {**row, **({"logo": logo} if logo else {})})
    rows[pid] = row
    image = f"![{row['name']}]({logo})\n\n" if logo else ""
    (folder / "README.md").write_text(f"# {row['name']}\n\n{image}{row['description']}\n\n[Plugin manifest](package.hub.json)\n", encoding="utf-8")

stable = {"apiVersion": 2, "packages": sorted(rows.values(), key=lambda row: row["id"])}
write(index, stable)
readme = args.market / "README.md"
body = readme.read_text(encoding="utf-8")
start, end = "<!-- marketplace:start -->", "<!-- marketplace:end -->"
lines = ["## Plugins", "", "| Plugin | Manifest |", "| --- | --- |"]
for row in stable["packages"]:
    lines.append(f"| [{row['name']}](packages/{row['id']}/) | [Manifest]({row['packageUrl']}) |")
section = start + "\n" + "\n".join(lines) + "\n" + end
body = body[:body.index(start)] + section + body[body.index(end)+len(end):] if start in body and end in body else body.rstrip() + "\n\n" + section + "\n"
readme.write_text(body, encoding="utf-8")
print(f"{len(stable['packages'])} plugin directories in market catalog.")
