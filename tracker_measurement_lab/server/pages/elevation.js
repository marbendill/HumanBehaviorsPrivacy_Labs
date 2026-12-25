// The site's own script: draws the height of the trail.
(() => {
  const canvas = document.getElementById("profile");
  const pen = canvas.getContext("2d");
  const heights = [40, 60, 95, 150, 205, 190, 130, 90, 70, 50];
  pen.fillStyle = "#4D9A9B";
  pen.beginPath();
  pen.moveTo(0, 240);
  heights.forEach((h, i) => pen.lineTo(i * 111, 240 - h));
  pen.lineTo(1000, 240);
  pen.fill();
})();
