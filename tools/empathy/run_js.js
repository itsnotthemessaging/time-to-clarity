require(process.env.BUNDLE || "./empathy_bundle.js");
const fs = require("fs"), path = require("path");
const [profile, ...files] = process.argv.slice(2);
const pages = files.map(f => EmpathyEval.buildPage("file://" + path.resolve(f), 200, fs.readFileSync(f, "utf8")));
const target = files.map(f => path.basename(f)).join(", ");
console.log(JSON.stringify(EmpathyEval.evaluate(pages, target, profile)));
