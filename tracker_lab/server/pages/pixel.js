// The practice pixel: reports the page view, then every button press with the button's words and the page's title.
(() => {
  const send = (event, more) => fetch("https://tracker.example/event", {
    method: "POST", mode: "no-cors", credentials: "include", keepalive: true,
    body: JSON.stringify({ event, page: document.title, ...more }),
  });
  send("Page view");
  document.addEventListener("click", (e) => {
    const button = e.target.closest("button");
    if (button) send("Button press", { button: button.textContent.trim() });
  }, true);
})();
