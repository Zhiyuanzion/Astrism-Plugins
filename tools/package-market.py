"""Produce marketplace packages from the existing Astrism build output.

One ZIP per plugin, original logo in that plugin's directory, and one
desktop bootstrap ZIP containing the default plugin ZIPs.
"""
import argparse
import base64
import hashlib
import json
import pathlib
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("build_assets", type=pathlib.Path)
parser.add_argument("bootstrap_catalog", type=pathlib.Path)
parser.add_argument("output", type=pathlib.Path)
parser.add_argument("market", type=pathlib.Path)
parser.add_argument("tag")
parser.add_argument("--repo", default="Zhiyuanzion/Astrism-Plugins")
args = parser.parse_args()
platform = "windows-x86_64"
base = f"https://github.com/{args.repo}/releases/download/{args.tag}"
raw = f"https://raw.githubusercontent.com/{args.repo}/main/packages"
read = lambda p: json.loads(p.read_bytes())
def write(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

args.output.mkdir(parents=True, exist_ok=True)
catalog_name = f"plugin-catalog-{platform}.json"
catalog = read(args.build_assets / catalog_name)
bootstrap = read(args.bootstrap_catalog)
defaults = {p["id"] for p in bootstrap["packages"] if p.get("firstInstall")}
for row in catalog["packages"]:
    pid = row["id"]
    manifest = read(args.build_assets / f"plugin-{pid}-{platform}.json")
    folder = args.market / "packages" / pid
    folder.mkdir(parents=True, exist_ok=True)
    logo = manifest.get("logo")
    if logo:
        ext = pathlib.PurePosixPath(logo).suffix.lower()
        data = manifest.get("assets", {}).get(logo)
        original = base64.b64decode(data) if data is not None else manifest["files"][logo].encode("utf-8")
        logo_name = "logo" + ext
        (folder / logo_name).write_bytes(original)
        row["logo"] = f"{raw}/{pid}/{logo_name}"
    name = f"{pid}-{platform}.zip"
    package = args.output / name
    artifact = manifest.get("backend", {}).get("artifacts", {}).get(platform)
    binary = None
    if artifact:
        binary = args.build_assets / pathlib.PurePosixPath(artifact["url"]).name
        if digest(binary) != artifact["sha256"]:
            raise ValueError(f"Backend checksum mismatch: {pid}")
        artifact["url"] = "bundle:backend/agent.exe"
    with zipfile.ZipFile(package, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.writestr("package.hub.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        if binary:
            z.write(binary, "backend/agent.exe")
    row.update(packageUrl=f"{base}/{name}", format="zip", sha256=digest(package),
               firstInstall=False, source="astrism")
    # A per-plugin directory is the source of the discovery metadata.
    metadata = {**row, "logo": logo_name} if logo else row
    write(folder / "market.json", metadata)
    image = f"![{row['name']}]({logo_name})\n\n" if logo else ""
    (folder / "README.md").write_text(
        f"# {row['name']}\n\n{image}{row['description']}\n\n[Download plugin ZIP]({row['packageUrl']})\n",
        encoding="utf-8",
    )
    selected = next(p for p in bootstrap["packages"] if p["id"] == pid)
    selected.update(row)
    selected["firstInstall"] = pid in defaults
    if pid in defaults:
        selected["packageUrl"] = f"astrism-dist:plugins/packages/{name}"
write(args.output / catalog_name, catalog)
with zipfile.ZipFile(args.output / "astrism-plugins-windows-x64-bootstrap.zip", "w", compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr("plugins/catalog.json", json.dumps(bootstrap, ensure_ascii=False, indent=2) + "\n")
    for row in bootstrap["packages"]:
        if row.get("firstInstall"):
            name = pathlib.PurePosixPath(row["packageUrl"]).name
            z.write(args.output / name, f"plugins/packages/{name}")
files = sorted(p for p in args.output.iterdir() if p.is_file() and p.name != "SHA256SUMS.txt")
(args.output / "SHA256SUMS.txt").write_text("".join(f"{digest(p)}  {p.name}\n" for p in files), encoding="ascii")
# Preserve independently published plugins when refreshing the Astrism package set.
index = args.market / "catalog" / f"{platform}.json"
stable = read(index) if index.exists() else {"apiVersion": 2, "packages": []}
ids = {p["id"] for p in catalog["packages"]}
independent = [p for p in stable["packages"] if p.get("source") != "astrism" and p["id"] not in ids]
bootstrap_file = args.output / "astrism-plugins-windows-x64-bootstrap.zip"
stable = {
    "apiVersion": 2,
    "packages": catalog["packages"] + independent,
    "bootstrap": {"url": f"{base}/{bootstrap_file.name}", "sha256": digest(bootstrap_file)},
}
write(index, stable)
readme = args.market / "README.md"
body = readme.read_text(encoding="utf-8")
start, end = "<!-- marketplace:start -->", "<!-- marketplace:end -->"
rows = ["## Plugins", "", "| Plugin | Download |", "| --- | --- |"]
for row in stable["packages"]:
    rows.append(f"| [{row['name']}](packages/{row['id']}/) | [ZIP]({row['packageUrl']}) |")
section = start + "\n" + "\n".join(rows) + "\n" + end
if start in body and end in body:
    body = body[:body.index(start)] + section + body[body.index(end)+len(end):]
else:
    body = body.rstrip() + "\n\n" + section + "\n"
readme.write_text(body, encoding="utf-8")

print(f"{len(catalog['packages'])} plugin ZIPs; {len(defaults)} local default packages.")
