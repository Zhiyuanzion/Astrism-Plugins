import { readFile, writeFile, mkdir } from "node:fs/promises";
import { basename, extname, join } from "node:path";

// The published manifest owns the original logo. Export it to the lightweight
// marketplace separately, so browsing never downloads a complete plugin.
const [releaseDir, bootstrapPath, iconsDir, repo = "Zhiyuanzion/Astrism-Plugins"] = process.argv.slice(2);
if (!releaseDir || !bootstrapPath || !iconsDir) throw Error("Usage: prepare-catalog.mjs <release-assets> <bootstrap-catalog> <icons>");
const catalogPath = join(releaseDir, "plugin-catalog-windows-x86_64.json");
const catalog = JSON.parse(await readFile(catalogPath, "utf8"));
const bootstrap = JSON.parse(await readFile(bootstrapPath, "utf8"));
await mkdir(iconsDir, { recursive: true });
for (const offer of catalog.packages) {
  const manifestName = basename(new URL(offer.packageUrl).pathname);
  const manifest = JSON.parse(await readFile(join(releaseDir, manifestName), "utf8"));
  const logo = manifest.logo;
  if (logo) {
    const ext = extname(logo).toLowerCase();
    const image = manifest.assets?.[logo] !== undefined
      ? Buffer.from(manifest.assets[logo], "base64")
      : typeof manifest.files?.[logo] === "string" ? Buffer.from(manifest.files[logo], "utf8") : null;
    if (image) {
      const filename = offer.id + ext;
      await writeFile(join(iconsDir, filename), image);
      offer.logo = `https://raw.githubusercontent.com/${repo}/main/icons/${filename}`;
      const local = bootstrap.packages.find(p => p.id === offer.id);
      if (local) local.logo = offer.logo;
    }
  }
  offer.firstInstall = false;
  offer.source = "astrism";
}
await writeFile(catalogPath, JSON.stringify(catalog, null, 2) + "\n");
await writeFile(bootstrapPath, JSON.stringify(bootstrap, null, 2) + "\n");
