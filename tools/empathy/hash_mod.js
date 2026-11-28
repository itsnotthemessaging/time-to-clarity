globalThis.window = globalThis; require("./empathy_inject.js");
const h = require("crypto").createHash("sha256").update(window.__mod.toString()).digest("hex");
console.log(h, window.__mod.toString().length);
