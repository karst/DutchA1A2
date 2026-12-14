/* Runs before first paint (not deferred): applies the colour theme chosen on the home page. */
try { var p = JSON.parse(localStorage.getItem("leernl-punten") || "{}").palette; if (p && p !== "standaard") document.documentElement.dataset.palette = p; } catch (e) {}
