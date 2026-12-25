// The site's own script. It remembers one choice of the
// visitor, the units of measure, until the browser closes.
if (!document.cookie.includes("units=")) {
  document.cookie = "units=metric; Path=/; Secure; SameSite=Lax";
}
