// Asks this browser for a test picture, a test sound and
// its settings, and sends home one number made of them.
(async () => {
  const canvas = document.createElement("canvas");
  const pen = canvas.getContext("2d");
  pen.font = "20px serif";
  pen.fillText("Sphinx of black quartz", 4, 40);
  const picture = canvas.toDataURL();

  const audio = new OfflineAudioContext(1, 5000, 44100);
  const tone = audio.createOscillator();
  const squeeze = audio.createDynamicsCompressor();
  tone.connect(squeeze).connect(audio.destination);
  tone.start();
  const sound = await audio.startRendering();
  const samples = sound.getChannelData(0).join();

  const gl = document.createElement("canvas").getContext("webgl");
  const card = gl?.getExtension("WEBGL_debug_renderer_info");
  const settings = {
    browser: navigator.userAgent,
    language: navigator.languages.join(),
    zone: Intl.DateTimeFormat().resolvedOptions().timeZone,
    screen: `${screen.width}x${screen.height}`,
    graphics: card ? gl.getParameter(card.UNMASKED_RENDERER_WEBGL) : "none",
  };
  const all = JSON.stringify(settings) + picture + samples;
  const bytes = new TextEncoder().encode(all);
  const hash = await crypto.subtle.digest("SHA-256", bytes);
  const device = [...new Uint8Array(hash)].slice(0, 8)
    .map((b) => b.toString(16).padStart(2, "0")).join("");
  navigator.sendBeacon("https://printmoss.example/report",
    JSON.stringify({ device, site: location.host, ...settings }));
})();
