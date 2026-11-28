"""
profiles.py — domain vocabularies for empathy_eval.py

Only six lists vary by industry. Everything else in empathy_eval.py — marketing
filler, trivializing claims, quantified-outcome regexes, attribution checks,
price detection, docs/gating/CTA structure — is domain-neutral and stays there.

Evidence for that split: Atlassian and Bentley (both non-security) scored 9.8 and
7.4 on Proof over claims, which uses only neutral machinery, while collapsing to
1.2 and 4.8 on Language, which is pure vocabulary. The structure was fine; the
words were wrong.

Add a vertical by copying a block and replacing the six lists. Seed them from
real sites rather than intuition — every lexicon gap found while building this
was discovered by running a site with --explain and reading the misfires, not by
brainstorming words.

    python3 empathy_eval.py https://example.com --profile devtools
    python3 empathy_eval.py --list-profiles
"""

# ---------------------------------------------------------------------------
# SECURITY — the original. Tuned against seven security vendor websites.
# ---------------------------------------------------------------------------

SECURITY = {
    "label": "Cybersecurity vendors — practitioner audience is SOC/GRC/AppSec",
    "org_context_label": "Understands the organizational context",
    "org_context_positive": "Beyond the SOC",

    "PRACTITIONER_TERMS": [
        "alert fatigue", "false positive", "false positives", "true positive",
        "triage", "detection engineering", "detection rule", "detection rules",
        "threat hunting", "threat hunt", "incident response", "on-call", "oncall",
        "runbook", "playbook", "tabletop", "post-mortem", "postmortem",
        "mean time to detect", "mean time to respond", "mttr", "mttd",
        "dwell time", "siem", "soar", "edr", "xdr", "ndr", "casb", "waf",
        "soc analyst", "tier 1", "tier 2", "tier 3", "blue team", "purple team",
        "red team", "pentest", "penetration test", "mitre att&ck", "att&ck",
        "sigma rule", "yara", "ioc", "iocs", "ttps", "kill chain",
        "log ingestion", "log volume", "telemetry", "data pipeline", "parsers",
        "cve", "cvss", "kev", "epss", "patch management", "vulnerability management",
        "attack surface", "asset inventory", "sbom", "iam", "pam", "least privilege",
        "mfa", "sso", "scim", "rbac", "secrets management", "key rotation",
        "egress", "lateral movement", "privilege escalation", "exfiltration",
        "honeypot", "deception", "endpoint agent", "agent overhead",
        "false negative", "signal to noise", "noise reduction", "tuning",
        "backlog", "ticket queue", "escalation path", "severity", "sev1", "p1",
        "change window", "maintenance window", "rollout", "canary",
        "shadow it", "byod", "zero day", "supply chain", "third-party risk",
        "oauth grant", "sspm", "nspm", "microsegmentation", "policy drift",
    ],

    "UNGLAMOROUS_REALITY": [
        "alert fatigue", "burnout", "understaffed", "short-staffed", "headcount",
        "hiring freeze", "budget constraint", "budget constraints", "flat budget",
        "do more with less", "tool sprawl", "vendor sprawl", "shelfware",
        "swivel chair", "copy and paste", "spreadsheet", "spreadsheets",
        "manual process", "manual work", "toil", "grunt work", "after hours",
        "3am", "3 a.m.", "weekend page", "pager", "paged", "on a friday",
        "noisy", "noise", "backlog", "technical debt", "legacy system",
        "understaffed team", "one-person security team", "team of one",
        "board pressure", "audit season", "questionnaire fatigue",
        "bottleneck", "bottlenecking", "heavy lifting", "manual effort",
        "manual assessment", "manual assessments", "manual questionnaire",
        "manual data entry", "manual research", "assessment fatigue",
        "cost center", "grind", "tedious", "repetitive work", "chasing vendors",
    ],

    "BURNED_BEFORE": [
        "shelfware", "failed deployment", "failed deployments", "rip and replace",
        "yet another tool", "another dashboard", "one more console",
        "overpromised", "over-promised", "overpromise", "broken promises",
        "didn't work", "didn't solve", "never lived up", "vaporware",
        "integration hell", "brittle integration", "integrations break",
        "poc that never", "we know you've been", "you've been burned",
        "burned before", "skeptical", "we get it", "sound familiar",
        "here's why that's hard", "why this is hard", "the hard part",
        "harder than it looks", "no silver bullet", "won't fix everything",
        "there's no magic", "honest about", "trade-off", "tradeoff",
        "trade-offs", "tradeoffs", "point-in-time", "point in time",
        "annual assessment", "annual assessments", "periodic assessment",
        "periodic assessments", "static controls", "can't keep up",
        "couldn't keep up", "no longer enough", "isn't enough",
        "legacy tools", "legacy security", "fall short", "falls short",
        "too blunt", "drives employees to workarounds", "work around",
    ],

    "FEARMONGERING": [
        "hackers are coming", "they're already inside", "you are the target",
        "you're the next target", "next victim", "don't be the next",
        "it's not if but when", "not if, but when", "ticking time bomb",
        "your worst nightmare", "catastrophic breach", "devastating attack",
        "cyber war", "cyber armageddon", "under attack right now",
        "no one is safe", "nowhere to hide", "attackers never sleep",
        "one click away from disaster", "your business could be destroyed",
        "can you afford not to", "the cost of doing nothing",
    ],

    "ORG_CONTEXT": [
        "legal team", "general counsel", "your counsel", "privacy team",
        "procurement", "procurement process", "purchase order", "vendor review",
        "security questionnaire", "vendor risk", "third-party review",
        "msa", "master service agreement", "dpa", "data processing agreement",
        "redlines", "contract review", "finance team", "cfo", "budget approval",
        "business case", "justify the spend", "justify the investment",
        "sell it internally", "get buy-in", "internal champion",
        "board of directors", "board deck", "audit committee", "risk committee",
        "cyber insurance", "insurance premium", "regulatory", "compliance team",
        "soc 2 report", "iso 27001 certificate", "fedramp", "hipaa baa",
        "pen test report", "trust center", "security review process",
        "roi", "total cost of ownership", "tco", "renewal", "seat count",
    ],

    "AUDIENCE_SEGMENTATION": [
        "for cisos", "for the ciso", "for security engineers", "for analysts",
        "for soc analysts", "for detection engineers", "for practitioners",
        "for the board", "for your board", "board-ready", "board reporting",
        "for security leaders", "for grc teams", "for it teams",
        "for developers", "by role", "choose your role", "executive summary",
        "technical deep dive", "technical details", "for the team doing the work",
    ],
}

# ---------------------------------------------------------------------------
# DEVTOOLS — seeded from Atlassian's site (Jira, Confluence, Rovo, enterprise
# and trust pages). Audience is developers, PMs, platform/SRE and IT service.
# ---------------------------------------------------------------------------

DEVTOOLS = {
    # Roles that identify a real person in THIS industry. These EXTEND the
    # industry-neutral list in empathy_eval.GENERAL_ROLE_ALTS (founder, VP,
    # author, C-suite, bare seniority words) rather than replacing it.
    "ROLE_ALTS": [
        r"dev\s*rel", r"developer\s+advocate", r"developer\s+experience",
        r"platform\s+(?:engineer|lead|architect)", r"sre\b",
        r"site\s+reliability\s+engineer", r"devops\s+\w+",
        r"tech\s+lead", r"engineering\s+(?:manager|director|lead)",
        r"data\s+(?:engineer|analyst|scientist|lead)",
        r"analytics\s+(?:engineer|lead)", r"ml\s+engineer",
    ],
    "label": "Developer & work-management tools — audience is engineers, PMs, platform/SRE",
    "org_context_label": "Understands the organizational context",
    "org_context_positive": "Beyond the immediate team",

    "PRACTITIONER_TERMS": [
        "sdlc", "ci/cd", "ci cd", "continuous integration", "continuous delivery",
        "pipeline", "pipelines", "build", "artifact", "repo", "repository",
        "pull request", "merge request", "code review", "branch", "trunk",
        "merge conflict", "rebase", "commit", "diff", "changelog",
        "deploy", "deployment", "rollback", "release", "staging", "canary",
        "feature flag", "blue-green", "hotfix", "regression", "flaky test",
        "test coverage", "unit test", "integration test", "linting",
        "sprint", "backlog", "epic", "story", "story points", "velocity",
        "burndown", "kanban", "standup", "retro", "retrospective", "wip limit",
        "roadmap", "okr", "kpi", "definition of done", "acceptance criteria",
        "triage", "on-call", "oncall", "incident", "postmortem", "post-mortem",
        "runbook", "sla", "slo", "sli", "error budget", "uptime", "latency",
        "p95", "p99", "observability", "telemetry", "tracing", "instrumentation",
        "sre", "devops", "devex", "developer experience", "platform team",
        "dora", "dora metrics", "space framework", "cycle time", "lead time",
        "deployment frequency", "change failure rate", "mttr",
        "itsm", "service desk", "ticket queue", "escalation", "swarm",
        "api", "rest api", "webhook", "sdk", "cli", "terraform",
        "technical debt", "tech debt", "refactor", "monorepo", "microservice",
        "rbac", "sso", "scim", "audit log", "data residency",
    ],

    "UNGLAMOROUS_REALITY": [
        "context switching", "context-switching", "tool sprawl", "tool switching",
        "busywork", "toil", "grunt work", "manual handoff", "manual handoffs",
        "copy and paste", "copy-paste", "spreadsheet", "spreadsheets",
        "status meeting", "status meetings", "meeting overload", "another meeting",
        "duplicate work", "duplicated effort", "silo", "silos", "siloed",
        "tribal knowledge", "institutional knowledge", "knowledge walks out",
        "onboarding time", "ramp-up", "flaky tests", "merge conflicts",
        "waiting on review", "review bottleneck", "blocked on", "waiting for",
        "scope creep", "shifting requirements", "firefighting", "fire drill",
        "technical debt", "legacy code", "legacy system", "backlog",
        "chasing updates", "chasing status", "hunting for", "digging through",
        "scattered across", "scattered tools", "fragmented", "handoff",
        "stale documentation", "out of date", "bottleneck", "heavy lifting",
        "manual effort", "repetitive", "tedious", "burnout", "headcount",
        "hiring freeze", "do more with less", "flat budget", "understaffed",
    ],

    "BURNED_BEFORE": [
        "shelfware", "failed migration", "failed rollout", "rip and replace",
        "yet another tool", "another dashboard", "one more tool",
        "tool fatigue", "low adoption", "nobody used it", "never adopted",
        "abandoned", "didn't stick", "didn't work", "didn't solve",
        "overpromised", "over-promised", "vaporware", "integration hell",
        "integrations break", "brittle", "vendor lock-in", "lock-in",
        "migration pain", "painful migration", "we know you've been",
        "you've been burned", "burned before", "skeptical", "we get it",
        "sound familiar", "why this is hard", "the hard part",
        "harder than it looks", "no silver bullet", "won't fix everything",
        "trade-off", "tradeoff", "trade-offs", "tradeoffs", "honest about",
        "legacy platforms", "legacy tools", "fall short", "falls short",
        "can't keep up", "couldn't keep up", "no longer enough",
    ],

    # The devtools analogue of fear-mongering: disruption panic and FOMO.
    "FEARMONGERING": [
        "fall behind", "left behind", "get left behind", "risk obsolescence",
        "become obsolete", "adapt or die", "disrupt or be disrupted",
        "your competitors are already", "everyone else is already",
        "don't get left", "the ai race", "race against", "or be replaced",
        "ai will replace", "extinction", "existential threat to your",
        "can you afford not to", "the cost of doing nothing",
        "before it's too late", "miss the boat",
    ],

    "ORG_CONTEXT": [
        "procurement", "purchase order", "vendor review", "vendor assessment",
        "security review", "security questionnaire", "legal team", "legal review",
        "general counsel", "redlines", "contract review", "msa",
        "data processing agreement", "dpa", "finance team", "cfo",
        "budget approval", "business case", "justify the spend",
        "justify the investment", "sell it internally", "get buy-in",
        "internal champion", "board", "board deck", "executive sponsor",
        "roi", "total cost of ownership", "tco", "renewal", "seat count",
        "per-seat", "license count", "enterprise agreement", "volume licensing",
        "soc 2", "iso 27001", "fedramp", "gdpr", "hipaa", "audit",
        "compliance", "data residency", "admin controls", "it approval",
        "change management", "rollout plan", "training", "enablement",
    ],

    "AUDIENCE_SEGMENTATION": [
        "for developers", "for engineers", "for product managers", "for pms",
        "for designers", "for it teams", "for platform teams", "for sre",
        "for leaders", "for leadership", "for executives", "for the board",
        "for admins", "for administrators", "by role", "choose your role",
        "executive summary", "technical deep dive", "technical details",
        "for the team doing the work", "individual contributors",
        "for small teams", "for enterprise",
    ],
}

# ---------------------------------------------------------------------------
# ENGINEERING — seeded from Bentley Systems and Cradlepoint/Ericsson. Audience
# is civil/structural engineers, contractors, owner-operators, network eng.
# ---------------------------------------------------------------------------

ENGINEERING = {
    # Extends empathy_eval.GENERAL_ROLE_ALTS; see the devtools note above.
    "ROLE_ALTS": [
        r"principal\s+engineer", r"design\s+engineer", r"structural\s+engineer",
        r"civil\s+engineer", r"project\s+engineer", r"mechanical\s+engineer",
        r"bim\s+(?:manager|lead|coordinator)", r"cad\s+(?:manager|lead)",
        r"surveyor", r"architect\s+of\s+record", r"drafter",
        r"construction\s+(?:manager|lead)", r"plant\s+manager",
    ],
    "label": "Infrastructure, AEC & network engineering — audience is designers, contractors, operators",
    "org_context_label": "Understands the organizational context",
    "org_context_positive": "Beyond the design team",

    "PRACTITIONER_TERMS": [
        "clash detection", "federated model", "federated models", "bim",
        "ifc", "cad", "2d", "3d", "4d", "5d", "digital twin", "digital twins",
        "point cloud", "lidar", "reality capture", "photogrammetry", "survey",
        "geotechnical", "subsurface", "borehole", "soil", "finite element",
        "settlement", "bearing capacity", "slope stability", "excavation",
        "alignment", "corridor", "superelevation", "cross section", "profile",
        "earthworks", "cut and fill", "drainage", "hydraulic", "hydrology",
        "structural analysis", "load case", "load combination", "reinforcement",
        "steel detailing", "rebar", "shop drawing", "as-built", "as built",
        "rfi", "rfis", "submittal", "submittals", "punch list", "snag list",
        "change order", "variation order", "tender", "bid", "boq",
        "takeoff", "quantity takeoff", "schedule of works", "gantt",
        "critical path", "sequencing", "constructibility", "buildability",
        "commissioning", "handover", "o&m", "asset lifecycle", "asset register",
        "maintenance planning", "condition assessment", "inspection",
        "gis", "geospatial", "coordinate system", "datum", "reference file",
        "drawing set", "revision", "markup", "redline", "issue register",
        "interoperability", "open standards", "data environment", "cde",
        # network / telecom engineering
        "wan", "lan", "sd-wan", "wwan", "ran", "baseband", "small cell",
        "neutral host", "das", "mimo", "network slicing", "carrier aggregation",
        "failover", "latency", "throughput", "uptime", "apn", "vpn",
        "zero trust", "east-west", "lateral movement", "attack surface",
    ],

    "UNGLAMOROUS_REALITY": [
        "rework", "redesign", "redesigns", "rfi backlog", "change orders",
        "drawing revisions", "version confusion", "latest version",
        "wrong revision", "out of date drawings", "stale data",
        "email attachments", "finding the latest file", "hunting for",
        "digging through", "scattered across", "scattered tools", "silo",
        "silos", "siloed", "disconnected data", "disconnected tools",
        "manual takeoff", "manual process", "manual effort", "manual handoff",
        "spreadsheet", "spreadsheets", "paper drawings", "printouts",
        "coordination meeting", "coordination meetings", "site delays",
        "delays", "cost overrun", "cost overruns", "over budget",
        "behind schedule", "scope creep", "clashes on site", "costly surprises",
        "unexpected ground conditions", "unforeseen", "uncertainty",
        "tribal knowledge", "knowledge walks out", "handover", "bottleneck",
        "toil", "tedious", "repetitive", "busywork", "headcount",
        "skills shortage", "skill shortages", "understaffed", "flat budget",
        "do more with less", "aging infrastructure", "legacy system",
    ],

    "BURNED_BEFORE": [
        "failed rollout", "failed implementation", "rip and replace",
        "yet another tool", "another platform", "one more system",
        "low adoption", "nobody used it", "never adopted", "abandoned",
        "didn't stick", "didn't work", "didn't solve", "overpromised",
        "over-promised", "vaporware", "integration hell", "integrations break",
        "brittle", "vendor lock-in", "lock-in", "proprietary format",
        "migration pain", "painful migration", "we get it", "sound familiar",
        "why this is hard", "the hard part", "harder than it looks",
        "no silver bullet", "won't fix everything", "trade-off", "tradeoff",
        "trade-offs", "tradeoffs", "honest about", "legacy platforms",
        "legacy tools", "outdated", "fall short", "falls short",
        "can't keep up", "couldn't keep up", "no longer enough",
        "point solution", "point solutions", "horizontal platforms",
    ],

    "FEARMONGERING": [
        "catastrophic failure", "collapse", "disaster waiting to happen",
        "before it's too late", "can you afford not to",
        "the cost of doing nothing", "fall behind", "left behind",
        "get left behind", "become obsolete", "adapt or die",
        "your competitors are already", "everyone else is already",
        "risk everything", "lives are at stake", "next headline",
    ],

    "ORG_CONTEXT": [
        "client", "owner", "owner-operator", "contractor", "subcontractor",
        "consultant", "procurement", "purchase order", "tender", "bid",
        "contract", "contract review", "contractual deliverable", "claim",
        "liability", "insurance", "bond", "permit", "permitting",
        "regulatory approval", "planning permission", "consent",
        "public consultation", "stakeholder", "stakeholders", "audit",
        "capital program", "capex", "opex", "budget approval", "business case",
        "justify the spend", "justify the investment", "board", "board deck",
        "executive", "roi", "total cost of ownership", "tco", "renewal",
        "seat count", "licensing", "enterprise agreement", "data residency",
        "iso 19650", "iso 27001", "soc 2", "compliance", "governance",
        "finance", "cfo", "legal", "general counsel", "reseller", "distributor",
    ],

    "AUDIENCE_SEGMENTATION": [
        "for engineers", "for designers", "for contractors", "for owners",
        "for owner-operators", "for project managers", "for it teams",
        "for operators", "for asset managers", "for executives",
        "for leadership", "for the board", "by role", "by discipline",
        "choose your role", "executive summary", "technical deep dive",
        "technical details", "for the team doing the work",
        "engineering firms", "public sector", "academic",
    ],
}

PROFILES = {
    "security": SECURITY,
    "devtools": DEVTOOLS,
    "engineering": ENGINEERING,
}

# Keys a profile must supply. empathy_eval validates against this.
REQUIRED_KEYS = [
    "PRACTITIONER_TERMS", "UNGLAMOROUS_REALITY", "BURNED_BEFORE",
    "FEARMONGERING", "ORG_CONTEXT", "AUDIENCE_SEGMENTATION",
]
