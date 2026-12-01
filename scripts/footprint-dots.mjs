// Generates _includes/footprint-dots.svg: a dot-matrix world map used by the
// "Academic Footprint" section. Run only when the map style needs to change:
//
//   npm install d3-geo@3.1.1 topojson-client@3.1.0 world-atlas@2.0.2
//   node scripts/footprint-dots.mjs > _includes/footprint-dots.svg
//
// Projection is equirectangular. Keep LON/LAT bounds in sync with
// _includes/footprint.html, which places pins with the same formula.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { geoContains } from "d3-geo";
import { feature } from "topojson-client";

const require = createRequire(import.meta.url);
const topo = JSON.parse(readFileSync(require.resolve("world-atlas/land-50m.json")));
const land = feature(topo, topo.objects.land);

const LON_MIN = -180, LON_MAX = 180, LAT_MAX = 80, LAT_MIN = -58;
const STEP = 1.8; // degrees between dots
const cols = Math.round((LON_MAX - LON_MIN) / STEP);
const rows = Math.round((LAT_MAX - LAT_MIN) / STEP);

let d = "";
for (let r = 0; r < rows; r++) {
  const lat = LAT_MAX - (r + 0.5) * STEP;
  for (let c = 0; c < cols; c++) {
    const lon = LON_MIN + (c + 0.5) * STEP;
    if (geoContains(land, [lon, lat])) d += `M${c + 0.5} ${r + 0.5}h0`;
  }
}
process.stdout.write(
  `<svg class="dotmap__dots" viewBox="0 0 ${cols} ${rows}" preserveAspectRatio="none" aria-hidden="true" focusable="false">` +
  `<path d="${d}" /></svg>\n`
);
