/* Runs before first paint (not deferred): applies the colour theme chosen on the home page. */
try { var p = JSON.parse(localStorage.getItem("leernl-punten") || "{}").palette; if (p && p !== "standaard") document.documentElement.dataset.palette = p; } catch (e) {}
/* The icon sprite URL with its version (from <meta name="leernl-icons">), for icons that scripts draw. */
try { var im = document.querySelector('meta[name="leernl-icons"]'); window.LEERNL_ICONS = im ? im.content : "/assets/icons/icons.svg"; } catch (e) { window.LEERNL_ICONS = "/assets/icons/icons.svg"; }
