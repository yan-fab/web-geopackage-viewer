# Web GeoPackage Viewer 🗺️ (WebGL — MapLibre GL JS)

A 100% client-side, GPU-accelerated web GIS viewer and thematic layer manager for **OGC GeoPackage (`.gpkg`)** and **GeoJSON** files. Analyze, stack, colorize, and inspect large spatial datasets (50,000+ polygons at 60 FPS) directly in your browser without desktop GIS software or backend servers.

## 🚀 Features (v2 — WebGL Engine)

- **60 FPS WebGL Rendering (MapLibre GL JS):** Replaces SVG DOM layers with GPU-accelerated rendering, smoothly handling 50k+ polygons without browser freezing.
- **Single-Pass SQLite WASM & Native GPKG-WKB Parser:** Opens `.gpkg` files once in memory (`sql.js` WebAssembly), reads **all vector feature tables** inside multi-layer GeoPackages, parses OGC GeoPackage Binary geometries directly, and immediately frees WASM memory.
- **Built-in Thematic Choropleth Styling:** Colorize any layer dynamically by any numeric (quantile breaks) or categorical attribute with 5 color palettes (`Viridis`, `Inferno`, `Blues`, `RdYlGn`, `Categorical`), opacity slider, outline toggle, and automatic floating legend.
- **Multi-Layer Stack Manager:** Drag-and-drop multiple `.gpkg` / `.geojson` files, reorder layers (`⬆️/⬇️`), toggle visibility, zoom to extent (`🎯`), switch basemaps (OpenStreetMap, Esri Dark Gray, Esri Light Gray, Esri Satellite), and inspect stacked features with a single click.
- **Interactive Attribute Table (`📊`):** Real-time full-text search, click-to-sort columns, and 1-click CSV export of filtered records.
- **URL Auto-Load:** Pre-load local or hosted datasets via query parameter: `http://localhost:8081/?file=data/layer1.gpkg,data/layer2.gpkg`.

## 🛠️ Tech Stack

- Pure HTML5, CSS3, and Vanilla JavaScript (zero build step).
- **[MapLibre GL JS](https://maplibre.org/):** Open-source WebGL vector map renderer (no API key required).
- **[sql.js (WASM)](https://sql.js.org/):** In-browser SQLite engine for reading OGC GeoPackage databases locally.
- **Custom OGC GPKG-WKB Binary Parser:** Lightweight pure-JS decoder supporting Point, LineString, Polygon, MultiPoint, MultiLineString, MultiPolygon, and GeometryCollection (`EPSG:4326` / `EPSG:4674`).

## 💻 How to run locally

Because WebAssembly (`.wasm`) and `fetch()` require HTTP (not `file://`), start the included static server:

```bash
# Starts a local HTTP server on port 8081
python run_server.py
```

Then open [http://localhost:8081](http://localhost:8081) and drag & drop your `.gpkg` or `.geojson` files onto the map.

## 📄 License

Licensed under the [MIT License](LICENSE).
