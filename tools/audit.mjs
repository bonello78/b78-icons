// Security audit of the bundle that Home Assistant loads.
// It fails unless b78-icons.js holds nothing but icon paths and the icon set registration.
import { readFileSync } from "node:fs";
import vm from "node:vm";

const file = process.argv[2] ?? "b78-icons.js";
const src = readFileSync(file, "utf8");
const errors = [];

// 1. Words that have no place in an icon set: network, code loading, storage, HA access.
const banned = [
  "fetch", "XMLHttpRequest", "WebSocket", "EventSource", "sendBeacon", "eval", "Function(",
  "import(", "importScripts", "localStorage", "sessionStorage", "indexedDB", "cookie",
  "hass", "postMessage", "setTimeout", "setInterval", "atob", "fromCharCode", "innerHTML",
  "createElement", "location", "navigator", "\\u", "\\x",
];
// Look only outside the icon paths, which are checked on their own below.
const code = src.replace(/"[MmLlHhVvCcSsQqTtAaZz0-9.,\-\s eE]*"/g, '""');
for (const word of banned) if (code.includes(word)) errors.push(`forbidden token: ${word}`);

// Stop here if the text check failed: the bundle is not run in that case.
if (errors.length) { console.error(errors.join("\n")); process.exit(1); }

// 2. Every icon is [path] or [path, viewBox] with SVG path characters only.
const sandbox = { window: {}, console: { info() {} } };
vm.runInNewContext(src, sandbox, { timeout: 1000 });
const keys = Object.keys(sandbox.window).sort().join(",");
if (keys !== "customIcons,customIconsets") errors.push(`unexpected globals on window: ${keys}`);
const set = sandbox.window.customIcons?.b78;
if (!set) errors.push("icon set b78 not registered");
else {
  const list = await set.getIconList();
  for (const { name } of list) {
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) errors.push(`bad icon name: ${name}`);
    const icon = await set.getIcon(name);
    if (!/^[MmLlHhVvCcSsQqTtAaZz0-9.,\-\s eE]+$/.test(icon.path)) errors.push(`bad path in ${name}`);
    if (!/^[0-9.\- ]+$/.test(icon.viewBox)) errors.push(`bad viewBox in ${name}`);
  }
  console.log(`checked ${list.length} icons`);
}

if (errors.length) { console.error(errors.join("\n")); process.exit(1); }
console.log("bundle audit passed");
