// "My street" card: latest reading from the home sensor via /api/my-weather.
// Hidden unless a reading under an hour old exists. Independent of weather.js.
(function () {
  "use strict";
  const MAX_AGE_MS = 60 * 60 * 1000;
  const card = document.getElementById("mine");
  if (!card) return;

  function ago(ms) {
    const m = Math.max(0, Math.round(ms / 60000));
    return m < 2 ? "just now" : m + " min ago";
  }
  function cell(label, value, unit) {
    const d = document.createElement("div");
    const b = document.createElement("div");
    b.className = "big";
    b.textContent = value;
    const s = document.createElement("small");
    s.textContent = unit;
    b.appendChild(s);
    const l = document.createElement("div");
    l.className = "mine-label";
    l.textContent = label;
    d.append(b, l);
    return d;
  }

  async function load() {
    try {
      const res = await fetch("/api/my-weather", { cache: "no-store" });
      if (!res.ok) throw new Error("none");
      const r = await res.json();
      const age = Date.now() - Date.parse(r.at);
      if (!(age >= -60000 && age < MAX_AGE_MS)) throw new Error("stale");
      document.getElementById("mine-body").replaceChildren(
        cell("Temperature", r.temp_c.toFixed(1), "°C"),
        cell("Humidity", Math.round(r.humidity_pct), "%"),
        cell("Pressure", Math.round(r.pressure_hpa), " hPa")
      );
      document.getElementById("mine-meta").textContent = "Updated " + ago(age);
      card.hidden = false;
    } catch (e) {
      card.hidden = true;
    }
  }
  load();
  setInterval(load, 5 * 60 * 1000);
})();
