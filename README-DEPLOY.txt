CRYPTOQUEST - STATIC WEBSITE

No Flask, no backend server, and no Python installation are needed.

LOCAL PREVIEW:
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Use Live Server on index.html (do NOT double-click index.html).
4. Open the Playground from the site navigation. Its first load needs internet to download Pyodide.
   Keep explorer.html, crypto-engine.js, and the python folder together in the same published folder.

PUBLISH FOR EVERYONE:
1. Upload all files and folders in this ZIP to a GitHub repository.
2. Open Settings > Pages.
3. Choose Deploy from a branch, select main and / (root), then Save.
4. Share the generated GitHub Pages URL.
   Netlify and Cloudflare Pages also work; publish directory is the ZIP root.

The Playground downloads Pyodide from its CDN on first use and runs the existing Python algorithms in the visitor's browser. An internet connection is required for that first load. The Playground will not work from a file:// address (double-clicking explorer.html); use Live Server or the published HTTPS website. Mission progress is saved locally in each browser. The Mission Lab unlocks each level only after the previous level is solved, and unlocks the next mission only after all three levels in the current mission are solved. Mission answers are client-side and therefore visible in browser code; do not use this for secure exams.
