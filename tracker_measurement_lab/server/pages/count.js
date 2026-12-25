// Analytics: a number for this visitor, kept in the cookies
// of the site itself, and one request for every page view.
(() => {
  const kept = document.cookie.match(/tw_id=(\w+)/);
  const id = kept ? kept[1] : "{{NEW_ID}}";
  document.cookie = `tw_id=${id}; Max-Age=63072000; Path=/; Secure; SameSite=Lax`;
  const home = new URL(document.currentScript.src).origin;
  const about = new URLSearchParams({
    visitor: id, site: location.host, title: document.title,
    screen: `${screen.width}x${screen.height}`,
  });
  new Image().src = `${home}/hit.gif?${about}`;
})();
