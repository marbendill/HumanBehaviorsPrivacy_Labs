// Reads the kinds of features a fingerprinter reads, from this browser, and sends them to the tracker.
// Nothing is stored: no cookie, no localStorage. The value is a SHA-256 of everything read.
(async () => {
  const canvas = document.getElementById("test"), g = canvas.getContext("2d");
  g.fillStyle = "#EAF2F2"; g.fillRect(0, 0, 360, 90);
  g.fillStyle = "#4D9A9B"; g.beginPath(); g.arc(310, 45, 32, 0, 7); g.fill();
  g.fillStyle = "#13475E"; g.font = "italic 27px Lato, sans-serif"; g.fillText("Quick lab test, 0123", 14, 40);
  g.fillStyle = "rgba(232, 65, 44, 0.6)"; g.font = "22px serif"; g.fillText("Quick lab test, 0123", 60, 68);
  const image = canvas.toDataURL();

  const width = (font) => { g.font = `40px ${font}`; return g.measureText("mmmmwwwwiiii").width; };
  const fonts = ["Arial", "Courier New", "DejaVu Sans", "Georgia", "Lato", "Liberation Serif", "Noto Color Emoji", "Ubuntu"]
    .filter((f) => width(`"${f}", monospace`) !== width("monospace") || width(`"${f}", serif`) !== width("serif"));
  const gl = document.createElement("canvas").getContext("webgl");
  const info = gl && gl.getExtension("WEBGL_debug_renderer_info");

  const features = {
    "Browser": navigator.userAgent,
    "Platform": navigator.platform,
    "Languages": navigator.languages.join(", "),
    "Time zone": Intl.DateTimeFormat().resolvedOptions().timeZone,
    "Screen": `${screen.width} x ${screen.height}, ${screen.colorDepth}-bit, scale ${devicePixelRatio}`,
    "Processor cores": String(navigator.hardwareConcurrency),
    "Memory": navigator.deviceMemory ? `${navigator.deviceMemory} GB` : "not given",
    "Touch points": String(navigator.maxTouchPoints),
    "Graphics": info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) : "not given",
    "Fonts found": fonts.join(", ") || "none of the list",
  };
  const bytes = new TextEncoder().encode(JSON.stringify(features) + image);
  const hash = [...new Uint8Array(await crypto.subtle.digest("SHA-256", bytes))].map((b) => b.toString(16).padStart(2, "0")).join("");
  await fetch("https://tracker.example/readout", {
    method: "POST", mode: "no-cors", credentials: "include", body: JSON.stringify({ features, image, value: hash.slice(0, 16) }),
  });
  document.getElementById("done").textContent = `${Object.keys(features).length} features and one test image read.`;
})();
