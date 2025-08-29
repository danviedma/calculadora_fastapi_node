const express = require("express");
const path = require("path");

const app = express();
app.use(express.json());
app.use(express.static(path.join(__dirname, "public")));

app.get("/api/health", async (req, res) => {
  try {
    const r = await fetch("http://backend:8000/health");
    const data = await r.json();
    res.json({ frontend: "ok", backend: data });
  } catch (e) {
    res.status(500).json({ error: "backend no disponible" });
  }
});

app.post("/api/calc", async (req, res) => {
  try {
    const r = await fetch("http://backend:8000/calc", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(req.body),
    });
    const data = await r.json();
    res.status(r.ok ? 200 : 400).json(data);
  } catch {
    res.status(500).json({ error: "No se pudo contactar al backend" });
  }
});


const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Frontend en :${PORT}`));
