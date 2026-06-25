# Web GeoPackage Viewer 🗺️

A 100% client-side web viewer and layer manager for **GeoPackage (.gpkg)** files. It allows you to analyze, stack, and inspect spatial maps directly in your browser without the need for heavy desktop GIS software (like QGIS) or complex backend database servers (like PostGIS).

![Viewer Screenshot](https://raw.githubusercontent.com/yan-fab/web-geopackage-viewer/master/docs/demo.png) *(Example image)*

## 🚀 Features

- **Native Browser Parsing (Serverless Frontend):** Leverages WebAssembly (WASM) to read the internal SQLite database of heavy local files without uploading data to any cloud or server.
- **Custom Layer Manager:** A sidebar interface for visual stacking. You can choose which map renders on top by changing the order in real-time (powered by Leaflet Z-Index Panes).
- **Attribute Table Viewer:** Inspect the "raw" tabular data injected inside each vector with a single click (📊). Tables automatically format themselves based on the file's actual columns and are limited to 1,000 simultaneous rows to prevent DOM freezing.
- **OGC Geometry Support:** Implemented using a geospatial variant of the `sql.js` package (maintained by the National Geospatial-Intelligence Agency - NGA), preventing missing mathematical function errors (`_RegisterExtensionFunctions.apply is not a function`).

## 🛠️ Tech Stack

- Pure HTML5, CSS3, and Vanilla Javascript.
- **[Leaflet](https://leafletjs.com/):** 2D map rendering engine and camera/zoom controls, featuring standard OpenStreetMap tiles as the basemap.
- **[sql.js (Custom Build)](https://github.com/ngageoint/geopackage-js):** SQLite database engine injected via WebAssembly.
- **[@ngageoint/geopackage](https://github.com/ngageoint/geopackage-js):** Javascript parser for OGC GeoPackage files.
- **[leaflet-geopackage](https://github.com/ngageoint/leaflet-geopackage):** Adapter plugin to translate GeoPackage entities into SVG/Canvas layers within Leaflet.

## 💻 How to run locally

For the WebAssembly (`.wasm`) to load properly in the browser, the HTML file *cannot* be opened via double-click (`file://`) due to strict CORS (Cross-Origin Resource Sharing) policies.
You must serve the page using a local static HTTP server. 

If you have Python installed, just run the following command in the same folder as the file:

```bash
# Starts an HTTP server on port 8081
python run_server.py
```
> The `run_server.py` file is just a simplified shortcut for the native module `python -m http.server 8081`.

After starting, open your browser and go to: [http://localhost:8081](http://localhost:8081).

## 📄 License

This project is licensed under the [MIT License](LICENSE). You are free to use, modify, and distribute it.
