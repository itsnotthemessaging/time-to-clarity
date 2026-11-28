(function (root) {
const LEX = {"PRACTITIONER_TERMS":["alert fatigue","false positive","false positives","true positive","triage","detection engineering","detection rule","detection rules","threat hunting","threat hunt","incident response","on-call","oncall","runbook","playbook","tabletop","post-mortem","postmortem","mean time to detect","mean time to respond","mttr","mttd","dwell time","siem","soar","edr","xdr","ndr","casb","waf","soc analyst","tier 1","tier 2","tier 3","blue team","purple team","red team","pentest","penetration test","mitre att&ck","att&ck","sigma rule","yara","ioc","iocs","ttps","kill chain","log ingestion","log volume","telemetry","data pipeline","parsers","cve","cvss","kev","epss","patch management","vulnerability management","attack surface","asset inventory","sbom","iam","pam","least privilege","mfa","sso","scim","rbac","secrets management","key rotation","egress","lateral movement","privilege escalation","exfiltration","honeypot","deception","endpoint agent","agent overhead","false negative","signal to noise","noise reduction","tuning","backlog","ticket queue","escalation path","severity","sev1","p1","change window","maintenance window","rollout","canary","shadow it","byod","zero day","supply chain","third-party risk"],"UNGLAMOROUS_REALITY":["alert fatigue","burnout","understaffed","short-staffed","headcount","hiring freeze","budget constraint","budget constraints","flat budget","do more with less","tool sprawl","vendor sprawl","shelfware","swivel chair","copy and paste","spreadsheet","spreadsheets","manual process","manual work","toil","grunt work","after hours","3am","3 a.m.","weekend page","pager","paged","on a friday","noisy","noise","backlog","technical debt","legacy system","understaffed team","one-person security team","team of one","board pressure","audit season","questionnaire fatigue","bottleneck","bottlenecking","heavy lifting","manual effort","manual assessment","manual assessments","manual questionnaire","manual data entry","manual research","assessment fatigue","cost center","grind","tedious","repetitive work","chasing vendors"],"MARKETING_SPEAK":["next generation","next-gen","best in class","industry leading","world-class","cutting edge","bleeding edge","revolutionary","game changing","paradigm shift","synergy","synergies","holistic","unparalleled","unmatched","unrivaled","state-of-the-art","military-grade","bank-grade","future-proof","turnkey","robust","seamless","seamlessly","frictionless","end-to-end platform","digital transformation","empower your","unlock the power","unleash","supercharge","reimagine","mission-critical solution","trusted by the world","leader in the","innovative solution"],"TRIVIALIZING":["effortless","effortlessly","one click","one-click","single click","zero effort","no configuration","no config required","set it and forget it","fully autonomous","hands-free security","simply install","just install","instantly secure","solved forever","eliminates all","100% of threats","stops every","catches everything","never miss","no false positives","no tuning required","works out of the box in minutes","easier than you think"],"DEPLOYMENT_CONTEXT":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"],"TRIVIALIZING_IN_CONTEXT":{"in minutes":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"],"in just minutes":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"],"in seconds":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"],"in a few minutes":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"],"in under an hour":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"],"within minutes":["deploy","deployed","deployment","install","installation","set up","setup","onboard","onboarding","get started","getting started","launch","rollout","roll out","up and running","time to value","implement","implementation","configure","configuration","live in","ready in","secure in","protected in","start seeing","see everything","full visibility","visibility in","start a test","first test","provision","connect your"]},"LIMITS_CONTEXT":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"HONESTY_IN_CONTEXT":{"we don't":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"we do not":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"methodology":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"release notes":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"changelog":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"status page":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"],"open source":["limit","limitation","cannot","can't","unable","scope","out of scope","not support","unsupported","gap","caveat","constraint","exclude","excluded","known issue","trade-off","tradeoff","won't","does not","doesn't","fails","false positive","accuracy","roadmap"]},"BURNED_BEFORE":["shelfware","failed deployment","failed deployments","rip and replace","yet another tool","another dashboard","one more console","overpromised","over-promised","overpromise","broken promises","didn't work","never lived up","vaporware","integration hell","brittle integration","integrations break","poc that never","we know you've been","you've been burned","burned before","skeptical","we get it","sound familiar","here's why that's hard","why this is hard","the hard part","harder than it looks","no silver bullet","won't fix everything","there's no magic","honest about","trade-off","tradeoff","trade-offs","tradeoffs","point-in-time","point in time","annual assessment","annual assessments","periodic assessment","periodic assessments","static controls","can't keep up","couldn't keep up","no longer enough","isn't enough"],"FEARMONGERING":["hackers are coming","they're already inside","you are the target","you're the next target","next victim","don't be the next","it's not if but when","not if, but when","ticking time bomb","your worst nightmare","catastrophic breach","devastating attack","cyber war","cyber armageddon","under attack right now","no one is safe","nowhere to hide","attackers never sleep","one click away from disaster","your business could be destroyed","can you afford not to","the cost of doing nothing"],"MANUFACTURED_URGENCY":["act now","before it's too late","time is running out","limited time only","limited spots","only a few left","last chance","the clock is ticking","every second counts","urgent action required","offer ends","while supplies last","don't miss out"],"OVER_EXPLAINING":["is the practice of protecting","refers to the process of","in simple terms","put simply","what is cybersecurity","cybersecurity is the practice","a firewall is a","malware is software","phishing is a type of","in other words, it means","let's start with the basics","101:","for those unfamiliar"],"AUDIENCE_SEGMENTATION":["for cisos","for the ciso","for security engineers","for analysts","for soc analysts","for detection engineers","for practitioners","for the board","for your board","board-ready","board reporting","for security leaders","for grc teams","for it teams","for developers","by role","choose your role","executive summary","technical deep dive","technical details","for the team doing the work"],"ORG_CONTEXT":["legal team","general counsel","your counsel","privacy team","procurement","procurement process","purchase order","vendor review","security questionnaire","vendor risk","third-party review","msa","master service agreement","dpa","data processing agreement","redlines","contract review","finance team","cfo","budget approval","business case","justify the spend","justify the investment","sell it internally","get buy-in","internal champion","board of directors","board deck","audit committee","risk committee","cyber insurance","insurance premium","regulatory","compliance team","soc 2 report","iso 27001 certificate","fedramp","hipaa baa","pen test report","trust center","security review process","roi","total cost of ownership","tco","renewal","seat count"],"HONESTY_MARKERS":["we do not do","what we don't do","not a fit","not the right fit","if you need x, we're not","limitations","known limitations","known issues","current limitations","on our roadmap","not yet supported","we're working on","we got this wrong","we made a mistake","postmortem","incident report","source available","no lock-in","export your data","cancel anytime","month-to-month","do not have access","does not have access","does not perform","does not include","does not replace","we cannot","it cannot","we can't","no access to","outside the scope","out of scope","dispute findings","dispute any","claim dispute","challenge findings","challenge or validate","challenging false positives","disputed","how we calculate","how it's calculated","rating explained"],"QUANT_PATTERNS":["\\b\\d{1,3}(?:\\.\\d+)?\\s?%","\\b\\d{1,3}(?:\\.\\d+)?x\\b","\\bfrom\\s+\\d[\\d,\\.]*\\s*\\w*\\s+to\\s+\\d[\\d,\\.]*","\\breduc\\w+\\s+(?:\\w+\\s+){0,4}by\\s+\\d","\\bcut\\s+(?:\\w+\\s+){0,4}by\\s+\\d","\\bsaved?\\s+\\d[\\d,\\.]*\\s+(?:hours?|days?|weeks?|fte)","\\b\\d[\\d,\\.]*\\s+(?:hours?|days?|weeks?)\\s+(?:saved|back|per)","\\bfrom\\s+\\d+\\s*(?:hours?|days?|minutes?)\\s+to\\s+\\d+","\\b\\d[\\d,]*\\+?[\\s\\-]?(?:second|minute|hour|day|week|month)s?\\b"],"GENERAL_ROLE_ALTS":["co.?founder","founder","owner","partner\\b","proprietor","author","advisor","adviser","editor","columnist","researcher","instructor","professor","lecturer","c[eotfiprm]o\\b","chro\\b","cpto\\b","chief\\s+\\w+(?:\\s+\\w+){0,2}\\s+officer","[se]vp\\b","vp\\b","vice\\s+president","head\\s+of\\s+\\w+","director\\s+of\\s+\\w+","lead\\s+of\\s+\\w+","(?:senior\\s+|sr\\.?\\s+|staff\\s+|principal\\s+|associate\\s+|global\\s+|lead\\s+)?(?:manager|director|head|lead|architect|analyst|engineer|officer|scientist|designer|consultant|strategist|specialist)","principal\\s+\\w+","staff\\s+engineer","engineering\\s+manager","\\w+\\s+team\\b"],"SECURITY_ROLE_ALTS":["ciso","cto","cio","cso","security\\s+(?:engineer|analyst|architect|lead|manager|leadership)","soc\\s+(?:analyst|manager|lead)","detection\\s+engineer","incident\\s+(?:responder|commander)","it\\s+manager","devops\\s+\\w+"],"PRIORITY_PATHS":["docs","documentation","developer","developers","api","reference","pricing","plans","customers","case-stud","case_stud","success","product","platform","solutions","how-it-works","why","security","trust","changelog","releases","blog","resources","about","company","manifesto","engineering"],"PROBE_PATHS":["/docs","/documentation","/docs/","/pricing","/plans","/customers","/changelog","/security","/trust","/status"],"_BUILTIN_SECURITY_LABELS":["Cybersecurity vendors \u2014 practitioner audience is SOC/GRC/AppSec","Understands the organizational context","Beyond the SOC"],"PROFILES":{},"VERSION":"2.0.2"};
const INL = {"score_practitioner_language":{"lists":[]},"score_validates_frustration":{"lists":[["we get it","sound familiar","if you've ever","you've probably","we've been there","our team ran a soc","we were practitioners","built by practitioners","we felt this","the reason this is hard"]]},"score_respects_intelligence":{"lists":[]},"score_org_context":{"lists":[["justify the spend","justify the investment","make the case","business case","board deck","board-ready","report to the board","sell it internally","get buy-in","executive summary","roi calculator","cost justification","budget request"],["procurement","security questionnaire","vendor review","msa","dpa","redlines","trust center","soc 2 report","purchase order","how to buy","buying process","contract"]]},"score_proof":{"lists":[{"plus":["powerful","comprehensive","advanced","intelligent","smart","complete visibility","total protection","enterprise-grade"]}]},"QUOTE_PATTERN":"[\u201c\\\"]([^\u201d\\\"]{60,600})[\u201d\\\"]"};
let P = {};
function loadProfile(name) {
const keys = ["PRACTITIONER_TERMS", "UNGLAMOROUS_REALITY", "BURNED_BEFORE", "FEARMONGERING",
"ORG_CONTEXT", "AUDIENCE_SEGMENTATION"];
P = { name };
if (name === "security") {
keys.forEach(k => P[k] = LEX[k].slice());
[P.label, P.orgLabel, P.orgPositive] = LEX._BUILTIN_SECURITY_LABELS;
P.roleAlts = LEX.SECURITY_ROLE_ALTS;
} else {
const p = LEX.PROFILES[name];
if (!p) throw new Error("Unknown profile " + name);
keys.forEach(k => P[k] = p[k].slice());
P.label = p.label || name;
P.orgLabel = p.org_context_label || LEX._BUILTIN_SECURITY_LABELS[1];
P.orgPositive = p.org_context_positive || LEX._BUILTIN_SECURITY_LABELS[2];
P.roleAlts = p.ROLE_ALTS || [];
}
const alts = Array.from(new Set([...LEX.GENERAL_ROLE_ALTS, ...P.roleAlts])).sort((a, b) => b.length - a.length);
P.title = new RegExp("\\b(" + alts.join("|") + ")\\b", "i");
}
const SKIP = new Set(["script", "style", "noscript", "svg", "head", "template"]);
const NL_END = new Set(["p", "div", "li", "h1", "h2", "h3", "h4", "br", "section"]);
let decode = s => s.replace(/&(#x[0-9a-f]+|#\d+|[a-z][a-z0-9]*);?/gi, (m, e) => {
if (e[0] === "#") { const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
return isFinite(n) ? String.fromCodePoint(n) : m; }
const t = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: "\xa0", rsquo: "\u2019", lsquo: "\u2018",
rdquo: "\u201d", ldquo: "\u201c", mdash: "\u2014", ndash: "\u2013", hellip: "\u2026", copy: "\xa9",
reg: "\xae", trade: "\u2122", middot: "\xb7", bull: "\u2022", eacute: "\xe9" }[e.toLowerCase()];
return t !== undefined ? t : m;
});
function setDecoder(fn) { decode = fn; }
function parseAttrs(s) {
const a = {}; const re = /([^\s=\/>"']+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g; let m;
while ((m = re.exec(s))) a[m[1].toLowerCase()] = decode(m[2] ?? m[3] ?? m[4] ?? "");
return a;
}
function buildPage(url, status, html) {
const chunks = [], links = []; let title = "", inTitle = false, skip = 0, emailInputs = 0, forms = 0;
const start = (tag, a) => {
if (SKIP.has(tag)) skip++;
if (tag === "title") inTitle = true;
if (tag === "a" && a.href) links.push(a.href);
if (tag === "form") forms++;
if (tag === "input") { const t = (a.type || "").toLowerCase(); const n = ((a.name || "") + (a.id || "") + (a.placeholder || "")).toLowerCase();
if (t === "email" || n.includes("email")) emailInputs++; }
if (tag === "img" || tag === "input" || tag === "button")
for (const k of ["alt", "value", "aria-label", "placeholder"]) if (a[k]) chunks.push(" " + a[k] + " ");
};
const end = tag => {
if (SKIP.has(tag) && skip) skip--;
if (tag === "title") inTitle = false;
if (NL_END.has(tag)) chunks.push("\n");
};
const data = d => { if (inTitle) title += d.trim(); if (skip === 0) chunks.push(d); };
let i = 0; const n = html.length;
while (i < n) {
const lt = html.indexOf("<", i);
if (lt < 0) { data(decode(html.slice(i))); break; }
if (lt > i) data(decode(html.slice(i, lt)));
if (html.startsWith("<!--", lt)) { const e = html.indexOf("-->", lt + 4); i = e < 0 ? n : e + 3; continue; }
if (html[lt + 1] === "!" || html[lt + 1] === "?") { const e = html.indexOf(">", lt); i = e < 0 ? n : e + 1; continue; }
const mEnd = /^<\/([a-zA-Z][^\s\/>]*)[^>]*>/.exec(html.slice(lt, lt + 200));
if (mEnd) { end(mEnd[1].toLowerCase()); i = lt + mEnd[0].length; continue; }
const mStart = /^<([a-zA-Z][^\s\/>]*)((?:[^>"']|"[^"]*"|'[^']*')*)>/.exec(html.slice(lt, lt + 20000));
if (!mStart) { data("<"); i = lt + 1; continue; }
const tag = mStart[1].toLowerCase(); let attrs = mStart[2]; const selfClose = /\/\s*$/.test(attrs);
if (selfClose) attrs = attrs.replace(/\/\s*$/, "");
start(tag, parseAttrs(attrs)); i = lt + mStart[0].length;
if (selfClose) { end(tag); continue; }
if (tag === "script" || tag === "style") {           // CDATA content, like html.parser
const close = new RegExp("</" + tag + "\\s*>", "i"); const rest = html.slice(i); const m = close.exec(rest);
const body = m ? rest.slice(0, m.index) : rest; if (body) data(body);
if (m) { end(tag); i += m.index + m[0].length; } else i = n;
}
}
let text = chunks.join("").replace(/[ \t\r\f\v]+/g, " ").replace(/\n\s*\n+/g, "\n").trim();
if (!text) text = html.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
return { url, status, html, text, title, links, forms, emailInputs,
get words() { return this.text.split(/\s+/).filter(Boolean).length; },
get path() { try { return new URL(this.url).pathname.toLowerCase(); } catch (e) { return ""; } } };
}
const cache = new Map();
const esc = s => s.replace(/[.*+?^${}()|[\]\\\/-]/g, "\\$&");
function phraseRx(p) {
if (!cache.has(p)) cache.set(p, new RegExp("(?<!\\w)" + esc(p).replace(/ /g, "[\\s\\-]+") + "(?!\\w)", "gi"));
const r = cache.get(p); r.lastIndex = 0; return r;
}
function snippet(text, s, e, pad = 70) {
const a = Math.max(0, s - pad), b = Math.min(text.length, e + pad);
const t = text.slice(a, b).replace(/\n/g, " ").replace(/\s+/g, " ").trim();
return (a > 0 ? "\u2026" : "") + t + (b < text.length ? "\u2026" : "");
}
const termKey = t => t.toLowerCase().replace(/[\s\-]+/g, "");
function findTerms(pages, terms) {
const groups = new Map(); for (const t of terms) { const k = termKey(t); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(t); }
const found = new Map();
for (const pg of pages) { if (!pg.text) continue;
for (const variants of groups.values()) { const starts = new Map();
for (const term of variants) for (const m of pg.text.matchAll(phraseRx(term))) if (!starts.has(m.index)) starts.set(m.index, m);
if (!starts.size) continue; const name = variants[0];
if (found.has(name)) { found.get(name).count += starts.size; continue; }
const m = starts.get(Math.min(...starts.keys())); found.set(name, { term: name, count: starts.size, snippet: snippet(pg.text, m.index, m.index + m[0].length), url: pg.url }); } }
return [...found.values()].sort((a, b) => b.count - a.count);
}
function findInContext(pages, mapping, win = 100) {
const found = new Map();
for (const pg of pages) { const text = pg.text; if (!text) continue; const low = text.toLowerCase();
for (const [phrase, ctx] of Object.entries(mapping)) {
for (const m of text.matchAll(phraseRx(phrase))) { const e = m.index + m[0].length;
if (/^\s*just\b/i.test(text.slice(e, e + 8))) continue;
const near = low.slice(Math.max(0, m.index - win), Math.min(text.length, e + win));
const hit = ctx.find(w => near.includes(w)); if (!hit) continue;
if (found.has(phrase)) { found.get(phrase).count++; continue; }
found.set(phrase, { term: `${phrase} (near '${hit}')`, count: 1, snippet: snippet(text, m.index, e), url: pg.url }); } } }
return [...found.values()].sort((a, b) => b.count - a.count);
}
function findRegex(pages, pats) {
const out = [];
for (const pg of pages) for (const p of pats) for (const m of pg.text.matchAll(new RegExp(p, "gi")))
out.push({ term: m[0].trim(), count: 1, snippet: snippet(pg.text, m.index, m.index + m[0].length), url: pg.url });
return out;
}
const containsAny = (h, needles) => { const l = h.toLowerCase(); return needles.filter(n => l.includes(n.toLowerCase())); };
const per1k = (c, w) => (w ? c / w * 1000 : 0);
const sum = (a, f) => a.reduce((s, x) => s + f(x), 0);
function pyRound(x, d) {                      // Python round(): exact binary value, ties to even
const exact = Math.abs(x).toFixed(Math.min(100, d + 60));      // exact decimal expansion of the double
const tail = exact.slice(exact.indexOf(".") + 1 + d);
if (/^50*$/.test(tail)) {                                      // a genuine .5 tie at digit d+1
const m = Math.pow(10, d), f = Math.floor(Math.abs(x) * m + 1e-9);
return Math.sign(x) * (f % 2 === 0 ? f : f + 1) / m; }
return Number(x.toFixed(d));                                   // toFixed rounds the exact binary value
}
const fmt1 = x => x.toFixed(1);
class Scorer {
constructor(key, name, weight) { this.r = { key, name, weight, score: 5.0, findings: [], fixes: [] }; }
plus(p, label, detail, ev) { this.r.score += p; this.r.findings.push({ label, kind: "plus", detail, evidence: ev || [] }); }
minus(p, label, detail, ev) { this.r.score -= p; this.r.findings.push({ label, kind: "minus", detail, evidence: ev || [] }); }
fix(pri, text) { this.r.fixes.push([pri, text]); }
done() { this.r.score = Math.max(0, Math.min(10, pyRound(this.r.score, 2)));
this.r.fixes.sort((a, b) => b[0] - a[0]); return this.r; }
}
function c1(pages, words) {
const s = new Scorer("practitioner_language", "Language reflects real practitioner experience", 23);
const prac = findTerms(pages, P.PRACTITIONER_TERMS), real = findTerms(pages, P.UNGLAMOROUS_REALITY);
const mktg = findTerms(pages, LEX.MARKETING_SPEAK);
const triv = findTerms(pages, LEX.TRIVIALIZING).concat(findInContext(pages, LEX.TRIVIALIZING_IN_CONTEXT));
if (prac.length) s.plus(Math.min(2.5, prac.length * 0.22), "Practitioner vocabulary",
`${prac.length} distinct insider terms (${fmt1(per1k(sum(prac, m => m.count), words))} per 1k words)`, prac.slice(0, 6));
else { s.minus(1.5, "No practitioner vocabulary", "Nothing a SOC analyst or detection engineer would recognize as their own language");
s.fix(9, "Replace abstract category language with the words practitioners actually use internally (triage, false positives, tuning, detection rules, on-call)."); }
if (real.length) s.plus(Math.min(2.0, real.length * 0.35), "Names the unglamorous reality",
`Acknowledges ${real.length} constraint(s) practitioners live with`, real.slice(0, 5));
else { s.minus(1.5, "Reality never acknowledged", "No mention of alert fatigue, staffing, budget pressure, tool sprawl or toil");
s.fix(9, "Name at least one unglamorous constraint out loud \u2014 alert fatigue, headcount, flat budget, tool sprawl, questionnaire season."); }
if (mktg.length) { const d = per1k(sum(mktg, m => m.count), words);
s.minus(Math.min(3.0, mktg.length * 0.3 + d * 0.4), "Marketing-speak", `${mktg.length} distinct filler phrases, ${fmt1(d)} per 1k words`, mktg.slice(0, 6));
s.fix(7, "Cut the superlative filler ('industry-leading', 'seamless', 'next-generation'). Each one costs credibility and says nothing."); }
if (triv.length) { s.minus(Math.min(2.5, triv.length * 0.45), "Pretends the problem is easy", `${triv.length} phrase(s) trivializing genuinely hard work`, triv.slice(0, 5));
s.fix(8, "Stop promising 'minutes', 'one click' or 'no tuning'. Practitioners know better and read it as a tell that you haven't done the job."); }
else s.plus(0.5, "Doesn't trivialize", "No 'effortless / in minutes / zero config' claims");
return s.done();
}
function c2(pages, words) {
const s = new Scorer("validates_frustration", "Validates the frustration, not just the problem", 18);
const burned = findTerms(pages, P.BURNED_BEFORE);
if (burned.length) s.plus(Math.min(3.5, burned.length * 0.55), "Acknowledges prior burn",
`${burned.length} signal(s) that past tooling disappointment is recognized`, burned.slice(0, 5));
else { s.minus(2.0, "No acknowledgement of prior disappointment", "Nothing about shelfware, failed rollouts, broken integrations or why the problem stayed unsolved");
s.fix(8, "Add a passage that names why this problem has resisted previous tools. Buyers who've been burned need that before they'll hear the pitch."); }
const home = pages[0];
if (home && home.text) {
const opening = home.text.split(/\s+/).filter(Boolean).slice(0, 180).join(" ");
const solves = /\b(we (?:solve|deliver|provide|eliminate)|our platform (?:solves|delivers)|the (?:only|first) platform|introducing)\b/i.test(opening);
const problemFirst = containsAny(opening, P.UNGLAMOROUS_REALITY.concat(P.BURNED_BEFORE)).length > 0 ||
/\b(problem|hard|struggle|broken|doesn'?t work|why)\b/i.test(opening);
if (solves && !problemFirst) { s.minus(2.0, "Leads with the solution", "Opening copy claims to solve the problem before establishing that it understands why the problem is hard",
[{ term: "opening", count: 1, snippet: opening.slice(0, 220) + "\u2026", url: home.url }]);
s.fix(7, "Rewrite the opening: earn the claim by describing the difficulty first, then say what you do about it."); }
else if (problemFirst) s.plus(1.5, "Problem before pitch", "Opening copy establishes the difficulty before the claim");
}
const voice = findTerms(pages, INL.score_validates_frustration.lists[0]);
if (voice.length) s.plus(Math.min(1.5, voice.length * 0.5), "Speaks from shared experience", "Copy positions the vendor as having lived the problem", voice.slice(0, 4));
return s.done();
}
function c3(pages, words) {
const s = new Scorer("respects_intelligence", "Respects their intelligence", 18);
const fear = findTerms(pages, P.FEARMONGERING), urg = findTerms(pages, LEX.MANUFACTURED_URGENCY);
const basic = findTerms(pages, LEX.OVER_EXPLAINING), seg = findTerms(pages, P.AUDIENCE_SEGMENTATION);
if (fear.length) { s.minus(Math.min(4.0, fear.length * 0.9), "Fear-mongering", `${fear.length} fear-based appeal(s)`, fear.slice(0, 5));
s.fix(10, "Delete the fear appeals. Practitioners already know the threat landscape; scaring them reads as a substitute for substance."); }
else s.plus(1.5, "No fear-mongering", "Threat framing stays factual");
if (urg.length) { s.minus(Math.min(2.0, urg.length * 0.7), "Manufactured urgency", `${urg.length} artificial-urgency phrase(s)`, urg.slice(0, 4));
s.fix(6, "Drop the countdown-clock language \u2014 it signals a sales motion, not a security one."); }
if (basic.length) { s.minus(Math.min(2.0, basic.length * 0.5), "Over-explains the basics", `${basic.length} passage(s) defining concepts a practitioner knows`, basic.slice(0, 4));
s.fix(5, "Move 101-level definitions to a separate education/board track so core product pages don't talk down to the buyer."); }
if (seg.length) s.plus(Math.min(2.0, seg.length * 0.45), "Distinguishes audiences", `${seg.length} signal(s) of role-specific paths (practitioner vs. exec/board)`, seg.slice(0, 5));
else { s.minus(1.0, "One-size-fits-all voice", "No visible distinction between the practitioner audience and the executive/board audience");
s.fix(7, "Split the narrative: a technical path for the people who'll operate it and an outcome path for the people who'll fund it. Make the split visible."); }
return s.done();
}
function c4(pages, words) {
const s = new Scorer("org_context", P.orgLabel, 18);
const org = findTerms(pages, P.ORG_CONTEXT);
if (org.length) s.plus(Math.min(4.0, org.length * 0.32), P.orgPositive, `${org.length} reference(s) to legal, finance, procurement, board or audit`, org.slice(0, 6));
else { s.minus(2.5, "Security in a vacuum", "No acknowledgement that buying and running this involves legal, finance, procurement or the board");
s.fix(9, "Address the parts of the deal that aren't technical: security questionnaires, redlines, procurement timelines, budget justification."); }
const up = findTerms(pages, INL.score_org_context.lists[0]);
if (up.length) s.plus(Math.min(2.0, up.length * 0.6), "Helps them sell upward", "Provides material for justifying the investment internally", up.slice(0, 4));
else s.fix(6, "Give buyers something to forward upward \u2014 a one-page business case, board-ready summary, or ROI framing they can reuse.");
const proc = findTerms(pages, INL.score_org_context.lists[1]);
if (proc.length) s.plus(Math.min(1.5, proc.length * 0.4), "Procurement friction addressed", "Names the paperwork path, not just the technical fit", proc.slice(0, 4));
return s.done();
}
function c5(pages, words) {
const s = new Scorer("proof", "Proof over claims", 23);
let quant = findRegex(pages, LEX.QUANT_PATTERNS);
const Z = /^(?:[$\xa3\u20ac]\s*)?0(?:[.,]0+)?\s*(?:%|[kmb]\b|\+)?$/i;
const dropped = quant.filter(m => Z.test(m.term.trim())); quant = quant.filter(m => !Z.test(m.term.trim()));
const uq = new Map(); quant.forEach(m => uq.set(m.term.toLowerCase(), m));   // later duplicates overwrite, like a dict
if (dropped.length) s.minus(1.0, "Figures render as zero", `${dropped.length} headline figure(s) reach the text stream as a placeholder zero \u2014 a count-up animation that never ran. Not counted as proof, because no text reader ever sees the number`, dropped.slice(0, 4));
if (uq.size) s.plus(Math.min(3.0, uq.size * 0.25), "Quantified outcomes", `${uq.size} distinct numeric claim(s)`, [...uq.values()].slice(0, 6));
else { s.minus(2.5, "No quantified outcomes", "Claims are adjectival; no numbers a buyer could test or repeat");
s.fix(10, "Replace adjectives with measured outcomes ('cut vendor review from 14 days to 4') \u2014 the single highest-leverage change for credibility."); }
const quotes = []; let attributed = 0, polished = 0; const QP = new RegExp(INL.QUOTE_PATTERN, "g");
for (const pg of pages) for (const m of pg.text.matchAll(QP)) { const body = m[1]; const e = m.index + m[0].length;
const tail = pg.text.slice(e, e + 160);
quotes.push({ term: "quote", count: 1, snippet: snippet(pg.text, m.index, e, 10), url: pg.url });
if (P.title.test(tail) || P.title.test(body)) attributed++;
if (/\b(game.?changer|best decision|hands down|absolutely love|couldn'?t be happier|blown away|no.?brainer|10x)\b/i.test(body)) polished++; }
if (quotes.length) { const ratio = attributed / quotes.length;
if (ratio >= 0.5) s.plus(1.5, "Attributed customer voices", `${attributed}/${quotes.length} quotes carry a real name/role`, quotes.slice(0, 3));
else { s.minus(1.0, "Thin attribution", `Only ${attributed}/${quotes.length} quotes are tied to an identifiable role`, quotes.slice(0, 3));
s.fix(6, "Attribute testimonials to a named person and role. Anonymous praise reads as manufactured."); }
if (polished) { s.minus(Math.min(1.5, polished * 0.6), "Over-polished testimonials", `${polished} quote(s) use marketing superlatives rather than how a practitioner talks`);
s.fix(5, "Use quotes that sound like speech \u2014 specific, slightly awkward, outcome-anchored \u2014 not 'game-changer'."); } }
else { s.minus(1.5, "No customer voices", "No quoted customers found on crawled pages"); s.fix(7, "Add customer voices with names, roles and specifics."); }
const honest = findTerms(pages, LEX.HONESTY_MARKERS).concat(findInContext(pages, LEX.HONESTY_IN_CONTEXT));
if (honest.length) s.plus(Math.min(2.5, honest.length * 0.4), "Honest about scope", `${honest.length} signal(s) of limits, roadmap gaps or transparency`, honest.slice(0, 5));
else { s.minus(1.5, "No stated limits", "Nothing about what the product doesn't do, known gaps, or who it isn't for");
s.fix(8, "Publish a 'what we don't do / who this isn't for' section. Stating limits is the cheapest credibility you can buy."); }
const adj = findTerms(pages, LEX.MARKETING_SPEAK.concat(INL.score_proof.lists[0].plus));
const ac = sum(adj, m => m.count), r = ac / Math.max(1, uq.size);
if (ac && r > 6) s.minus(Math.min(2.0, r * 0.12), "Adjectives outrun evidence", `${ac} superlative uses vs. ${uq.size} numeric claims (${fmt1(r)}:1)`, adj.slice(0, 5));
return s.done();
}
const CRITERIA = [c1, c2, c3, c4, c5];
function grade(t) { return t >= 85 ? "A" : t >= 75 ? "B" : t >= 62 ? "C" : t >= 50 ? "D" : "F"; }
function verdict(t) {
if (t >= 85) return "A practitioner would read this and think 'this company gets what my day actually looks like.'";
if (t >= 75) return "Mostly credible to a practitioner, with a few passages that still read like they were written for the CEO.";
if (t >= 62) return "Half-and-half. A practitioner would find something real here but would have to wade through marketing to reach it.";
if (t >= 50) return "This reads like it was written for the buyer's boss. A practitioner would skim it and go look for the docs.";
return "A practitioner would bounce. The copy checks marketing boxes and shows little evidence of knowing the job.";
}
function topFixes(criteria, n) {
const out = [];
for (const c of criteria) { const def = (10 - c.score) / 10;
for (const [pri, text] of c.fixes) out.push([pyRound(pri * (0.5 + def) * (c.weight / 20), 2), c.name, text]); }
out.sort((a, b) => b[0] - a[0]); const seen = new Set(), u = [];
for (const it of out) { if (seen.has(it[2])) continue; seen.add(it[2]); u.push(it); }
return u.slice(0, n);
}
function evaluate(pages, target, profile = "security") {
loadProfile(profile);
const good = pages.filter(p => p.status === 200 && p.text && p.words >= 25);
if (!good.length) throw new Error("No readable pages");
const words = sum(good, p => p.words);
const criteria = CRITERIA.map(f => f(good, words));
const total = pyRound(sum(criteria, c => c.score / 10 * c.weight), 1);
return { target, version: LEX.VERSION + "-js", profile, total_score: total, grade: grade(total), verdict: verdict(total),
pages_analyzed: good.map(p => ({ url: p.url, status: p.status, words: p.words, title: p.title })),
criteria: criteria.map(c => ({ key: c.key, name: c.name, weight: c.weight, score_out_of_10: c.score,
weighted_points: pyRound(c.score / 10 * c.weight, 2), findings: c.findings })),
priority_fixes: topFixes(criteria, 10).map(([p, c, t]) => ({ priority: p, criterion: c, recommendation: t })) };
}
async function crawl(startUrl, maxPages = 8) {
const get = async u => { try { const r = await fetch(u, { credentials: "omit" });
return buildPage(r.url, r.status, await r.text()); } catch (e) { return { url: u, status: 0, text: "", words: 0, links: [] }; } };
const root = await get(startUrl); const pages = [root];
if (root.status !== 200 || !root.text) return pages;
const ru = new URL(root.url), base = `${ru.protocol}//${ru.host}`, domain = ru.host.replace("www.", "");
const norm = u => u.replace(/\/+$/, "").toLowerCase();
const prio = path => { path = path.toLowerCase(); for (let i = 0; i < LEX.PRIORITY_PATHS.length; i++) if (path.includes(LEX.PRIORITY_PATHS[i])) return LEX.PRIORITY_PATHS.length - i; return 0; };
const seen = new Set([norm(root.url)]), cand = [];
for (const href of root.links) { let abs; try { abs = new URL(href.split("#")[0].trim(), root.url); } catch (e) { continue; }
if (!/^https?:$/.test(abs.protocol)) continue; if (!abs.host.replace("www.", "").includes(domain)) continue;
const a = abs.href; if (seen.has(norm(a))) continue;
if (/\.(pdf|zip|png|jpe?g|gif|svg|mp4|xml|json|css|js)$/i.test(abs.pathname)) continue;
const sc = prio(abs.pathname); if (sc) { cand.push([sc, a]); seen.add(norm(a)); } }
for (const p of LEX.PROBE_PATHS) { const u = base + p; if (!seen.has(norm(u))) { cand.push([prio(p) - 1, u]); seen.add(norm(u)); } }
cand.sort((a, b) => b[0] - a[0]);
for (const [, u] of cand) { if (pages.length >= maxPages) break; const pg = await get(u); if (pg.status === 200 && pg.words > 40) pages.push(pg); }
return pages;
}
root.EmpathyEval = { buildPage, evaluate, crawl, setDecoder, loadProfile };
})(typeof window !== "undefined" ? window : globalThis);