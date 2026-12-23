
importScripts(
  "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.js"
);

let pyodide = null;

async function initialize() {
  if (!pyodide) {
    pyodide = await loadPyodide();
  }
}

self.onmessage = async (event) => {
  const code = event.data.code;

  try {
    await initialize();

    pyodide.setStdout({
      batched: (text) => {
        self.postMessage({ type: "stdout", text });
      }
    });

    pyodide.setStderr({
      batched: (text) => {
        self.postMessage({ type: "stderr", text });
      }
    });

    await pyodide.runPythonAsync(code);

    self.postMessage({ type: "complete", success: true });

  } catch (error) {
    self.postMessage({
      type: "complete",
      success: false,
      error: String(error)
    });
  }
};
