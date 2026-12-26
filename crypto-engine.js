(() => {
  let runtimePromise;
  const PY_FILES = [
    "caesar_web.py", "playfair_web.py", "hill_web.py", "des_web.py",
    "aes_web.py", "rsa_web.py", "playfair.py", "aes.py", "hill.py",
    "caesar.py", "des.py", "rsa.py", "hashing_web.py"
  ];
  async function loadRuntime() {
    if (window.location.protocol === "file:") {
      throw new Error("The Playground cannot run when opened by double-clicking the HTML file. Open the project with VS Code Live Server, or publish it on GitHub Pages. Keep the python folder beside explorer.html.");
    }
    if (!runtimePromise) runtimePromise = (async () => {
      if (typeof loadPyodide !== "function") throw new Error("The Python engine did not load. Check your internet connection, then refresh the page.");
      const pyodide = await loadPyodide({ indexURL: "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/" });
      pyodide.FS.mkdirTree("/home/pyodide/cryptoquest");
      for (const file of PY_FILES) {
        const response = await fetch("./python/" + file);
        if (!response.ok) throw new Error("Could not load " + file + ". Make sure the complete python folder was uploaded beside explorer.html.");
        pyodide.FS.writeFile("/home/pyodide/cryptoquest/" + file, await response.text());
      }
      await pyodide.runPythonAsync(`
import sys
sys.path.insert(0, "/home/pyodide/cryptoquest")
from caesar_web import encryption as caesar_encrypt, decryption as caesar_decrypt
from playfair_web import execute_playfair
from hill_web import execute_hill
from des_web import execute_des
from aes_web import execute_aes
from rsa_web import execute_rsa
from hashing_web import execute_hashing

def execute_crypto(algorithm, operation, message, key):
    if algorithm == "caesar":
        shift = int(key)
        if operation == "encrypt": return caesar_encrypt(message, shift)
        if operation == "decrypt": return caesar_decrypt(message, shift)
        raise ValueError("Invalid operation")
    if algorithm == "playfair": return execute_playfair(message, key, operation)
    if algorithm == "hill": return execute_hill(message, operation, key)
    if algorithm == "des": return execute_des(message, key, operation)
    if algorithm == "aes": return execute_aes(message, key, operation)
    if algorithm == "rsa": return execute_rsa(message, key, operation)
    if algorithm == "hashing": return execute_hashing(message, key)
    raise ValueError("Unknown algorithm")
`);
      return pyodide;
    })();
    return runtimePromise;
  }
  window.executeCryptoInBrowser = async function (algorithm, operation, message, key) {
    const pyodide = await loadRuntime();
    const fn = pyodide.globals.get("execute_crypto");
    try {
      const result = fn(algorithm, operation, message, key);
      return result && typeof result.toJs === "function" ? result.toJs() : String(result);
    } finally { fn.destroy(); }
  };
})();
