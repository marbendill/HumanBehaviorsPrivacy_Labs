// The ad slot: one picture that you see, one pixel that you
// do not see, and sometimes a second company that buys the slot.
(() => {
  const home = "https://larkspan.example";
  const banner = new Image();
  banner.className = "ad";
  banner.alt = "Practice ad";
  banner.src = `${home}/banner.svg`;
  document.getElementById("ad").append(banner);
  new Image().src = `${home}/view?site=${location.host}`;
  if ("{{BUYER}}") {
    new Image().src = `https://{{BUYER}}.example/win?site=${location.host}`;
  }
})();
