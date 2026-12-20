// Hyperlocal reading from the BME280 on "berry" (a Raspberry Pi at home).
//
// GET  /api/my-weather  -> latest reading as JSON, or 404 if none has arrived.
// POST /api/my-weather  -> berry pushes a reading. Needs "Authorization: Bearer <WX_TOKEN>".
//
// Berry sits behind a private network, so it pushes here instead of being
// fetched. The latest reading lives in the KV namespace bound as WX; the page
// decides whether it is fresh enough to show.
//
// Bindings (Pages project settings): KV namespace WX, secret WX_TOKEN.

const KEY = "latest";
const RANGES = { temp_c: [-20, 60], humidity_pct: [0, 100], pressure_hpa: [800, 1100] };

function json(body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...extra },
  });
}

// Compare through a hash so length and early mismatch do not leak timing.
async function sameSecret(a, b) {
  const h = async (s) => new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)));
  const [x, y] = await Promise.all([h(a), h(b)]);
  let diff = 0;
  for (let i = 0; i < x.length; i++) diff |= x[i] ^ y[i];
  return diff === 0;
}

export async function onRequestGet({ env }) {
  if (!env.WX) return json({ error: "not configured" }, 503);
  const raw = await env.WX.get(KEY);
  if (!raw) return json({ error: "no reading yet" }, 404);
  return new Response(raw, {
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "public, max-age=60" },
  });
}

export async function onRequestPost({ request, env }) {
  if (!env.WX || !env.WX_TOKEN) return json({ error: "not configured" }, 503);
  const auth = request.headers.get("authorization") || "";
  if (!auth.startsWith("Bearer ") || !(await sameSecret(auth.slice(7), env.WX_TOKEN))) {
    return json({ error: "unauthorized" }, 401);
  }
  if (+request.headers.get("content-length") > 1024) return json({ error: "too large" }, 413);

  let body;
  try { body = await request.json(); } catch { return json({ error: "bad json" }, 400); }

  const reading = { at: new Date().toISOString() };
  for (const [k, [lo, hi]] of Object.entries(RANGES)) {
    const v = body && body[k];
    if (typeof v !== "number" || !Number.isFinite(v) || v < lo || v > hi) {
      return json({ error: `bad ${k}` }, 400);
    }
    reading[k] = Math.round(v * 10) / 10;
  }
  await env.WX.put(KEY, JSON.stringify(reading));
  return json({ ok: true, at: reading.at });
}

export const onRequest = () => json({ error: "method not allowed" }, 405, { allow: "GET, POST" });
