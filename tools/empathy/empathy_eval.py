#!/usr/bin/env python3
"""
empathy_eval.py — score a cybersecurity vendor website on practitioner empathy.

Implements the "Empathy Indicator" rubric: does the messaging reflect real
practitioner experience, or is it checking marketing boxes?

Zero required dependencies (stdlib only). Optionally uses `requests` and
`beautifulsoup4` if they happen to be installed.

Usage:
    python3 empathy_eval.py https://vendor.com
    python3 empathy_eval.py https://vendor.com --max-pages 12 --explain
    python3 empathy_eval.py --file sample.html
    python3 empathy_eval.py https://vendor.com --json report.json --markdown report.md
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import textwrap
import time
from dataclasses import dataclass, field
from html.parser import HTMLParser
from typing import Dict, Iterable, List, Optional, Tuple
from urllib.parse import urljoin, urlparse

__version__ = "2.0.2"

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36 EmpathyEval/1.0"
)

# ---------------------------------------------------------------------------
# 1. Lexicons — edit these to tune the evaluator to your market
# ---------------------------------------------------------------------------

PRACTITIONER_TERMS = [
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
]

UNGLAMOROUS_REALITY = [
    "alert fatigue", "burnout", "understaffed", "short-staffed", "headcount",
    "hiring freeze", "budget constraint", "budget constraints", "flat budget",
    "do more with less", "tool sprawl", "vendor sprawl", "shelfware",
    "swivel chair", "copy and paste", "spreadsheet", "spreadsheets",
    "manual process", "manual work", "toil", "grunt work", "after hours",
    "3am", "3 a.m.", "weekend page", "pager", "paged", "on a friday",
    "noisy", "noise", "backlog", "technical debt", "legacy system",
    "understaffed team", "one-person security team", "team of one",
    "board pressure", "audit season", "questionnaire fatigue",
    # Enterprise vendors describe the same drudgery in different words.
    "bottleneck", "bottlenecking", "heavy lifting", "manual effort",
    "manual assessment", "manual assessments", "manual questionnaire",
    "manual data entry", "manual research", "assessment fatigue",
    "cost center", "grind", "tedious", "repetitive work", "chasing vendors",
]

MARKETING_SPEAK = [
    # NOTE: entries are written with SPACES, never hyphens. _phrase_regex turns
    # every space into [\s\-]+, so "next generation" already matches
    # "next-generation". Listing both spellings double-counted the same phrase
    # and inflated the marketing-speak penalty on every site.
    "next generation", "next-gen", "best in class",
    "industry leading", "world-class",
    "cutting edge", "bleeding edge", "revolutionary",
    "game changing", "paradigm shift", "synergy", "synergies",
    "holistic", "unparalleled", "unmatched", "unrivaled", "state-of-the-art",
    "military-grade", "bank-grade", "future-proof", "turnkey", "robust",
    "seamless", "seamlessly", "frictionless", "end-to-end platform",
    "digital transformation", "empower your", "unlock the power",
    "unleash", "supercharge", "reimagine", "mission-critical solution",
    "trusted by the world", "leader in the", "innovative solution",
]

TRIVIALIZING = [
    # Unconditional: these trivialize the work no matter where they appear.
    "effortless", "effortlessly", "one click", "one-click", "single click",
    "zero effort", "no configuration", "no config required",
    "set it and forget it", "fully autonomous", "hands-free security",
    "simply install", "just install", "instantly secure", "solved forever",
    "eliminates all", "100% of threats", "stops every", "catches everything",
    "never miss", "no false positives", "no tuning required",
    "works out of the box in minutes", "easier than you think",
]

# Words that turn a duration into an ease-of-adoption promise.
DEPLOYMENT_CONTEXT = [
    "deploy", "deployed", "deployment", "install", "installation",
    "set up", "setup", "onboard", "onboarding", "get started",
    "getting started", "launch", "rollout", "roll out", "up and running",
    "time to value", "implement", "implementation", "configure",
    "configuration", "live in", "ready in", "secure in", "protected in",
    "start seeing", "see everything", "full visibility", "visibility in",
    "start a test", "first test", "provision", "connect your",
]

# Duration claims are only trivializing when they describe how fast you can
# adopt the product. "the loop closes with a fix, in minutes" is a factual
# statement about a workflow; "deploy in minutes" is a promise about ease.
# Gating on nearby context stops the rule firing on legitimate latency claims.
TRIVIALIZING_IN_CONTEXT = {
    "in minutes": DEPLOYMENT_CONTEXT,
    "in just minutes": DEPLOYMENT_CONTEXT,
    "in seconds": DEPLOYMENT_CONTEXT,
    "in a few minutes": DEPLOYMENT_CONTEXT,
    "in under an hour": DEPLOYMENT_CONTEXT,
    "within minutes": DEPLOYMENT_CONTEXT,
}

LIMITS_CONTEXT = [
    "limit", "limitation", "cannot", "can't", "unable", "scope", "out of scope",
    "not support", "unsupported", "gap", "caveat", "constraint", "exclude",
    "excluded", "known issue", "trade-off", "tradeoff", "won't", "does not",
    "doesn't", "fails", "false positive", "accuracy", "roadmap",
]

# Phrases that read as candour in one register and as a boast in another.
# "We don't just hand you an issue" is marketing; "we don't scan closed-source
# binaries" is a limit. The bare term matched both until a run where four
# vendors scored an honesty credit for sentences that admitted nothing:
#   "We don't JUST provide a score; we provide complete visibility"
#   "Acme prices based on the testing methodology"     (a pricing sentence)
#   "Read latest release notes."                       (navigation furniture)
HONESTY_IN_CONTEXT = {
    "we don't": LIMITS_CONTEXT,
    "we do not": LIMITS_CONTEXT,
    "methodology": LIMITS_CONTEXT,
    "release notes": LIMITS_CONTEXT,
    "changelog": LIMITS_CONTEXT,
    "status page": LIMITS_CONTEXT,
    "open source": LIMITS_CONTEXT,
}

BURNED_BEFORE = [
    "shelfware", "failed deployment", "failed deployments", "rip and replace",
    "yet another tool", "another dashboard", "one more console",
    "overpromised", "over-promised", "overpromise", "broken promises",
    "didn't work", "never lived up", "vaporware", "integration hell",
    "brittle integration", "integrations break", "poc that never",
    "we know you've been", "you've been burned", "burned before",
    "skeptical", "we get it", "sound familiar", "here's why that's hard",
    "why this is hard", "the hard part", "harder than it looks",
    "no silver bullet", "won't fix everything", "there's no magic",
    "honest about", "trade-off", "tradeoff", "trade-offs", "tradeoffs",
    # Naming why the incumbent approach failed. Weaker than "you've been burned
    # by a vendor" — it indicts a methodology, not a broken promise — but it is
    # still an acknowledgement that the status quo let the buyer down.
    "point-in-time", "point in time", "annual assessment", "annual assessments",
    "periodic assessment", "periodic assessments", "static controls",
    "can't keep up", "couldn't keep up", "no longer enough", "isn't enough",
]

FEARMONGERING = [
    "hackers are coming", "they're already inside", "you are the target",
    "you're the next target", "next victim", "don't be the next",
    "it's not if but when", "not if, but when", "ticking time bomb",
    "your worst nightmare", "catastrophic breach", "devastating attack",
    "cyber war", "cyber armageddon", "under attack right now",
    "no one is safe", "nowhere to hide", "attackers never sleep",
    "one click away from disaster", "your business could be destroyed",
    "can you afford not to", "the cost of doing nothing",
]

MANUFACTURED_URGENCY = [
    # Deliberately narrow. Bare "limited time" and "don't wait" fire on ordinary
    # product copy ("other providers have limited time free offers", "don't wait
    # weeks for an assessment"), which is description, not manufactured urgency.
    "act now", "before it's too late", "time is running out",
    "limited time only", "limited spots", "only a few left", "last chance",
    "the clock is ticking", "every second counts", "urgent action required",
    "offer ends", "while supplies last", "don't miss out",
]

OVER_EXPLAINING = [
    "is the practice of protecting", "refers to the process of",
    "in simple terms", "put simply", "what is cybersecurity",
    "cybersecurity is the practice", "a firewall is a", "malware is software",
    "phishing is a type of", "in other words, it means",
    "let's start with the basics", "101:", "for those unfamiliar",
]

AUDIENCE_SEGMENTATION = [
    "for cisos", "for the ciso", "for security engineers", "for analysts",
    "for soc analysts", "for detection engineers", "for practitioners",
    "for the board", "for your board", "board-ready", "board reporting",
    "for security leaders", "for grc teams", "for it teams",
    "for developers", "by role", "choose your role", "executive summary",
    "technical deep dive", "technical details", "for the team doing the work",
]

ORG_CONTEXT = [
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
]

HONESTY_MARKERS = [
    "we do not do", "what we don't do", "not a fit",
    "not the right fit", "if you need x, we're not", "limitations",
    "known limitations", "known issues", "current limitations",
    "on our roadmap", "not yet supported", "we're working on",
    "we got this wrong", "we made a mistake", "postmortem", "incident report",
    "source available",
    "no lock-in", "export your data", "cancel anytime", "month-to-month",
    # Scope limits stated in the third person — the register enterprise vendors
    # actually use when saying what their product cannot see or do.
    "do not have access", "does not have access", "does not perform",
    "does not include", "does not replace", "we cannot", "it cannot",
    "we can't", "no access to", "outside the scope", "out of scope",
    # Admitting the product can be wrong, and publishing the correction path.
    "dispute findings", "dispute any", "claim dispute", "challenge findings",
    "challenge or validate", "challenging false positives", "disputed",
    "how we calculate", "how it's calculated", "rating explained",
]

SELF_EDUCATION = [
    "documentation", "docs", "api reference", "developer guide",
    "quickstart", "getting started", "sandbox", "free tier", "free trial",
    "self-serve", "self-service", "try it", "playground", "demo environment",
    "open source", "github", "community slack", "discord",
    "pricing", "transparent pricing", "how it works", "architecture",
]

DEMO_GATE_TERMS = [
    "request a demo", "book a demo", "get a demo", "schedule a demo",
    "talk to sales", "contact sales", "speak with an expert",
    "get started - talk to", "request pricing", "contact us for pricing",
    "request access", "get a quote",
]

POPUP_SIGNATURES = [
    "drift.com", "driftt.com", "intercom", "qualified.com", "js.hs-scripts",
    "leadin", "optinmonster", "exit-intent", "exitintent", "sleeknote",
    "privy.js", "wisepops", "hellobar", "popupmaker", "modal-popup",
    "lightbox-form", "data-exit-intent", "sumo.com", "getsitecontrol",
]

# Regexes for quantified proof
QUANT_PATTERNS = [
    r"\b\d{1,3}(?:\.\d+)?\s?%",
    r"\b\d{1,3}(?:\.\d+)?x\b",
    r"\bfrom\s+\d[\d,\.]*\s*\w*\s+to\s+\d[\d,\.]*",
    r"\breduc\w+\s+(?:\w+\s+){0,4}by\s+\d",
    r"\bcut\s+(?:\w+\s+){0,4}by\s+\d",
    r"\bsaved?\s+\d[\d,\.]*\s+(?:hours?|days?|weeks?|fte)",
    r"\b\d[\d,\.]*\s+(?:hours?|days?|weeks?)\s+(?:saved|back|per)",
    r"\bfrom\s+\d+\s*(?:hours?|days?|minutes?)\s+to\s+\d+",
    # Time-to-outcome metrics: "96-hour feedback loop", "within 24 hours",
    # "30+ days". These are the most common proof points in security copy and
    # were being missed entirely by the patterns above.
    r"\b\d[\d,]*\+?[\s\-]?(?:second|minute|hour|day|week|month)s?\b",
]

# A currency figure alone says nothing — it might be what the vendor charges or
# what a customer saved. These two lists decide which.
PRICE_CONTEXT = [
    "starting at", "starts at", "per month", "per user", "per seat", "per year",
    "/mo", "/month", "/user", "/seat", "billed annually", "billed monthly",
    "subscription", "license", "licence", "per license", "plan", "pricing",
    "price", "add to cart", "purchase", "buy now", "list price", "msrp",
    "12-month", "annual subscription", "seat count", "tier",
]
NOT_PRICE_CONTEXT = [
    "saved", "saving", "savings", "cost reduction", "reduced cost", "roi",
    "return on investment", "revenue", "annual revenue", "worth", "value of",
    "avoided", "prevented", "breaches prevented", "in damages", "budget of",
    "contract value", "funding", "raised", "backed by", "valuation",
]

PRICE_AMOUNT = re.compile(r"[$€£¥]\s?\d[\d,]*(?:\.\d{2})?\s*(?:USD|EUR|GBP|K|M|million|billion)?",
                          re.I)

# Roles that identify a real person in any industry. These apply on EVERY
# profile and must stay industry-neutral.
#
# This list exists because of a measured defect. TITLE_PATTERN used to hold only
# the security vocabulary now in SECURITY_ROLE_ALTS, and it was the single global
# lexicon in an instrument whose other six lists all swap per profile — so nobody
# noticed it was industry-specific. A data-tooling vendor was reported as having
# "only 5/11 quotes tied to an identifiable role" when all eleven carried a name,
# a role and a company. The six it could not see were four founders, an SVP and
# an author: the word "founder" appeared nowhere in the instrument.
#
# A quote attributed to the co-founder of Looker is not weak attribution.
GENERAL_ROLE_ALTS = [
    # Founders, owners, independents — the commonest advocates outside enterprise IT
    r"co.?founder", r"founder", r"owner", r"partner\b", r"proprietor",
    # Authors, analysts and advisors who lend a name to a product
    r"author", r"advisor", r"adviser", r"editor", r"columnist",
    r"researcher", r"instructor", r"professor", r"lecturer",
    # C-suite, including the ones that are not "chief X officer" in prose
    r"c[eotfiprm]o\b", r"chro\b", r"cpto\b",
    r"chief\s+\w+(?:\s+\w+){0,2}\s+officer",
    # VP family. "SVP Product" has no word boundary before "VP", so bare SVP/EVP
    # has to be matched explicitly rather than relying on a `vp` alternative.
    r"[se]vp\b", r"vp\b", r"vice\s+president",
    # "of"-qualified bylines
    r"head\s+of\s+\w+", r"director\s+of\s+\w+", r"lead\s+of\s+\w+",
    # Bare seniority words. Real bylines read "Manager, Third Party Risk" or
    # "Senior Director GRC" — no "of", no domain qualifier.
    r"(?:senior\s+|sr\.?\s+|staff\s+|principal\s+|associate\s+|global\s+|lead\s+)?"
    r"(?:manager|director|head|lead|architect|analyst|engineer|officer|"
    r"scientist|designer|consultant|strategist|specialist)",
    r"principal\s+\w+", r"staff\s+engineer", r"engineering\s+manager",
    r"\w+\s+team\b",
]

# Profile-specific roles. The built-in default is security; profiles.py may
# supply its own ROLE_ALTS to extend (not replace) GENERAL_ROLE_ALTS.
SECURITY_ROLE_ALTS = [
    r"ciso", r"cto", r"cio", r"cso",
    r"security\s+(?:engineer|analyst|architect|lead|manager|leadership)",
    r"soc\s+(?:analyst|manager|lead)", r"detection\s+engineer",
    r"incident\s+(?:responder|commander)", r"it\s+manager", r"devops\s+\w+",
]

ROLE_ALTS = SECURITY_ROLE_ALTS


def build_title_pattern() -> "re.Pattern":
    """Compile TITLE_PATTERN from the general roles plus the active profile's.

    Longest alternatives first so that `co-founder` wins over `founder` and
    `head of product` over bare `head` — the match text is reported in evidence
    snippets, so which alternative wins is visible to a reader.
    """
    alts = sorted(set(GENERAL_ROLE_ALTS) | set(ROLE_ALTS), key=len, reverse=True)
    return re.compile(r"\b(" + "|".join(alts) + r")\b", re.I)


TITLE_PATTERN = build_title_pattern()


# Regression fixtures for the role lexicon.
#
# These are the eleven bylines from the run that exposed the defect: six were
# invisible to the then security-only vocabulary, so a vendor whose testimonials
# all carried a name, a role and a company was reported as having "only 5/11
# quotes tied to an identifiable role".
#
# PERSON AND COMPANY NAMES ARE INVENTED. The **role strings are verbatim** from
# the real bylines, because those are what the lexicon has to match and they are
# the whole point of the fixture. Keep it that way: this file ships inside a
# shareable skill package, so real customer names must never be reintroduced
# here, and the role formats must never be "tidied" into a house style — the
# defect was caused by assuming bylines look tidier than they do.
#
# Any edit to GENERAL_ROLE_ALTS or a profile's ROLE_ALTS must keep all eleven
# matching on every profile, and must not start matching the negatives.
ROLE_FIXTURES_POSITIVE = [
    "A. Mercer, Head of Customer & Data, Northwind Retail",
    "B. Oyelaran, Co-founder & CPO, Tidewater Labs",
    "C. Vance, Founder, Vance Analytics",
    "D. Ishikawa, Founder, Pinebrook (ex-Acme)",
    "E. Novak, AI Architect, Kestrel Underwriting",
    "F. Dubois, SVP Product, Meridian Media",
    "G. Patel, Lead Data Analyst, Halcyon Software",
    "H. Lindqvist, Co-founder of Loomis",
    "I. Okonkwo, Data & Analytics Lead, Fenwick & Blake",
    "J. Haraldsson, Senior Analytics Engineer, Grove Delivery",
    "K. Abernathy, Author & Advisor, Foundations of Data Engineering",
]

# Security bylines, to prove the original vocabulary was extended, not replaced.
ROLE_FIXTURES_SECURITY = [
    "L. Reyes, CISO, Caldera Health",
    "M. Thorne, SOC Analyst, Blackwater Logistics",
    "N. Sato, Detection Engineer, Ironvale Bank",
]

ROLE_FIXTURES_NEGATIVE = [
    "Posted on Tuesday",
    "Read the announcement",
    "Our platform is fast",
    "Start free. No credit card.",
    "Databases, spreadsheets, CSVs",
    "Turn your data into trustworthy answers",
]


def self_test() -> int:
    """Role-lexicon and criteria-weight regression checks."""
    failures: List[str] = []
    checks = 0

    for prof in ("security", "devtools", "engineering"):
        load_profile(prof)
        for s in ROLE_FIXTURES_POSITIVE:
            checks += 1
            if not TITLE_PATTERN.search(s):
                failures.append(f"{prof}: should match, did not -> {s}")
        for s in ROLE_FIXTURES_NEGATIVE:
            checks += 1
            m = TITLE_PATTERN.search(s)
            if m:
                failures.append(f"{prof}: false positive {m.group(1)!r} -> {s}")

    load_profile("security")
    for s in ROLE_FIXTURES_SECURITY:
        checks += 1
        if not TITLE_PATTERN.search(s):
            failures.append(f"security vocabulary lost -> {s}")

    # Profile swapping must be reversible. load_profile() writes into globals(),
    # so "go back to security" has to actively restore, not merely return. The
    # original code returned early and left the previous profile's six lists in
    # place: a three-profile comparison in one process scored engineering's
    # lexicon and printed "profile: security" above it.
    for other in ("devtools", "engineering"):
        load_profile(other)
        load_profile("security")
        for key in _SWAPPABLE_KEYS:
            checks += 1
            if list(globals()[key]) != _BUILTIN_SECURITY[key]:
                failures.append(
                    f"{key} not restored after load_profile({other!r}) -> "
                    f"security: {len(globals()[key])} terms, expected "
                    f"{len(_BUILTIN_SECURITY[key])}")
        checks += 1
        if PROFILE_LABEL != _BUILTIN_SECURITY_LABELS[0]:
            failures.append(f"PROFILE_LABEL not restored after {other}")

    # Each profile must actually differ from security on at least one list,
    # otherwise a swap that silently no-ops would pass the check above.
    for other in ("devtools", "engineering"):
        load_profile(other)
        checks += 1
        if all(list(globals()[k]) == _BUILTIN_SECURITY[k] for k in _SWAPPABLE_KEYS):
            failures.append(f"profile {other} is identical to security on all swappable lists")
    load_profile("security")

    # Weights are read by RUNNING each criterion, not by regex-parsing this
    # file. The first version matched `Scorer(...)` in inspect.getsource(), and
    # it silently reported a total of 0 the moment anything renormalised the
    # source whitespace — which an anonymisation pass promptly did. A test that
    # parses its own source text fails for reasons unrelated to the thing it
    # tests, and reports that failure as a defect in the thing it tests.
    checks += 1
    probe = [Page(url="http://probe.invalid/",
                  html="<html><body><h1>h</h1><p>a few words for the scorer</p></body></html>",
                  text="h a few words for the scorer", title="t", links=[], status=200)]
    total = sum(fn(probe, 7).weight for fn in CRITERIA_FUNCS)
    if total != 100:
        failures.append(f"criteria weights total {total}, expected 100")

    checks += 1
    if any(fn.__name__ == "score_design_ux" for fn in CRITERIA_FUNCS):
        failures.append("score_design_ux is registered; this instrument scores words only")

    if failures:
        print(f"\n  FAIL  {len(failures)} of {checks} checks\n")
        for f in failures:
            print("   -", f)
        return 1
    print(f"\n  PASS  {checks} checks  ·  role lexicon on 3 profiles · "
          f"weights total 100 · words-only criteria set\n")
    return 0

QUOTE_PATTERN = re.compile(r"[“\"]([^”\"]{60,600})[”\"]")

# ---------------------------------------------------------------------------
# 1b. Profiles — the six lists above that vary by industry
# ---------------------------------------------------------------------------
#
# The lexicons defined above are the SECURITY defaults, kept inline so this file
# still runs standalone. profiles.py, if present alongside it, supplies the same
# six lists for other verticals; --profile swaps them in at startup.
#
# Everything else — marketing filler, trivializing claims, quantified-outcome
# regexes, attribution, price detection, docs/gating/CTA structure — is
# domain-neutral and is NOT swapped.

ACTIVE_PROFILE = "security"
PROFILE_LABEL = "Cybersecurity vendors — practitioner audience is SOC/GRC/AppSec"
ORG_CONTEXT_LABEL = "Understands the organizational context"
ORG_CONTEXT_POSITIVE = "Beyond the SOC"

# Snapshot of the built-in security lexicon, taken before any profile can
# overwrite it. load_profile() writes profile lists straight into globals(),
# so without this snapshot there is nothing to restore "security" FROM, and
# load_profile("security") after any other profile silently leaves the other
# profile's lists in place. Found 10 Nov 2026; see INSTRUMENT_DRIFT_LOG.
_SWAPPABLE_KEYS = ("PRACTITIONER_TERMS", "UNGLAMOROUS_REALITY", "BURNED_BEFORE",
                   "FEARMONGERING", "ORG_CONTEXT", "AUDIENCE_SEGMENTATION")
_BUILTIN_SECURITY = {k: list(globals()[k]) for k in _SWAPPABLE_KEYS}
_BUILTIN_SECURITY_LABELS = (PROFILE_LABEL, ORG_CONTEXT_LABEL, ORG_CONTEXT_POSITIVE)


def available_profiles() -> Dict[str, str]:
    try:
        import profiles  # type: ignore
    except ImportError:
        return {"security": PROFILE_LABEL + "  (built in)"}
    return {k: v.get("label", "") for k, v in profiles.PROFILES.items()}


def load_profile(name: str) -> None:
    """Swap the six domain lists. Raises SystemExit with a helpful message."""
    global ACTIVE_PROFILE, PROFILE_LABEL, ORG_CONTEXT_LABEL, ORG_CONTEXT_POSITIVE
    global ROLE_ALTS, TITLE_PATTERN
    if name == "security":
        # Restore the built-in lists explicitly. Returning early WITHOUT this
        # leaves whichever profile was loaded previously in globals(), so a
        # second run in the same process scores "security" with another
        # domain's lexicon and reports it as security.
        #
        # NOTE: this restores the module built-ins (97 practitioner terms), not
        # profiles.PROFILES["security"] (102). The two have drifted apart and
        # the profiles.py entry has never been reachable, so every security
        # score this project has published used the built-ins. Adopting the
        # profiles.py entry would silently move every historical number, so it
        # is left as an open decision rather than changed here.
        g = globals()
        for key in _SWAPPABLE_KEYS:
            g[key] = list(_BUILTIN_SECURITY[key])
        PROFILE_LABEL, ORG_CONTEXT_LABEL, ORG_CONTEXT_POSITIVE = _BUILTIN_SECURITY_LABELS
        ACTIVE_PROFILE = "security"
        ROLE_ALTS = SECURITY_ROLE_ALTS
        TITLE_PATTERN = build_title_pattern()
        return
    try:
        import profiles  # type: ignore
    except ImportError:
        raise SystemExit(
            f"\n  --profile {name} needs profiles.py next to empathy_eval.py.\n"
            f"  Only the built-in 'security' profile is available without it.\n")
    if name not in profiles.PROFILES:
        opts = ", ".join(sorted(profiles.PROFILES))
        raise SystemExit(f"\n  Unknown profile '{name}'. Available: {opts}\n")
    p = profiles.PROFILES[name]
    missing = [k for k in profiles.REQUIRED_KEYS if k not in p]
    if missing:
        raise SystemExit(f"\n  Profile '{name}' is missing: {', '.join(missing)}\n")
    g = globals()
    for key in profiles.REQUIRED_KEYS:
        g[key] = p[key]
    ACTIVE_PROFILE = name
    PROFILE_LABEL = p.get("label", name)
    ORG_CONTEXT_LABEL = p.get("org_context_label", ORG_CONTEXT_LABEL)
    ORG_CONTEXT_POSITIVE = p.get("org_context_positive", ORG_CONTEXT_POSITIVE)
    # Roles EXTEND the general list rather than replacing it. A profile that
    # supplies no ROLE_ALTS still recognises founders, VPs and authors.
    ROLE_ALTS = p.get("ROLE_ALTS", [])
    TITLE_PATTERN = build_title_pattern()


PRIORITY_PATHS = [
    "docs", "documentation", "developer", "developers", "api", "reference",
    "pricing", "plans", "customers", "case-stud", "case_stud", "success",
    "product", "platform", "solutions", "how-it-works", "why",
    "security", "trust", "changelog", "releases", "blog", "resources",
    "about", "company", "manifesto", "engineering",
]

PROBE_PATHS = [
    "/docs", "/documentation", "/docs/", "/pricing", "/plans",
    "/customers", "/changelog", "/security", "/trust", "/status",
]


# ---------------------------------------------------------------------------
# 2. Fetching + HTML extraction
# ---------------------------------------------------------------------------

class _TextExtractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "head", "template"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.chunks: List[str] = []
        self.links: List[str] = []
        self.title: str = ""
        self._skip_depth = 0
        self._in_title = False
        self.forms = 0
        self.email_inputs = 0
        self.iframes = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self._skip_depth += 1
        if tag == "title":
            self._in_title = True
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "form":
            self.forms += 1
        if tag == "input":
            t = (a.get("type") or "").lower()
            n = ((a.get("name") or "") + (a.get("id") or "") +
                 (a.get("placeholder") or "")).lower()
            if t == "email" or "email" in n:
                self.email_inputs += 1
        if tag == "iframe":
            self.iframes += 1
        if tag in ("img", "input", "button"):
            for key in ("alt", "value", "aria-label", "placeholder"):
                if a.get(key):
                    self.chunks.append(" " + a[key] + " ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip_depth:
            self._skip_depth -= 1
        if tag == "title":
            self._in_title = False
        if tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "br", "section"):
            self.chunks.append("\n")

    def handle_data(self, data):
        if self._in_title:
            self.title += data.strip()
        if self._skip_depth == 0:
            self.chunks.append(data)

    def text(self) -> str:
        raw = "".join(self.chunks)
        raw = re.sub(r"[ \t\r\f\v]+", " ", raw)
        raw = re.sub(r"\n\s*\n+", "\n", raw)
        return raw.strip()


@dataclass
class Page:
    url: str
    status: int
    html: str = ""
    text: str = ""
    title: str = ""
    links: List[str] = field(default_factory=list)
    forms: int = 0
    email_inputs: int = 0
    error: str = ""

    @property
    def path(self) -> str:
        return urlparse(self.url).path.lower()

    @property
    def words(self) -> int:
        return len(self.text.split())


BROWSER_HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Cache-Control": "no-cache",
}


def fetch(url: str, timeout: int = 20, insecure: bool = False) -> Page:
    """Fetch a URL using requests if available, else urllib."""
    try:
        import requests  # type: ignore

        r = requests.get(url, headers=BROWSER_HEADERS, timeout=timeout,
                         allow_redirects=True, verify=not insecure)
        page = _build_page(str(r.url), r.status_code, r.text)
        if r.status_code != 200:
            page.error = f"HTTP {r.status_code}"
        return page
    except ImportError:
        pass
    except Exception as exc:  # network / TLS / etc.
        return Page(url=url, status=0, error=f"{type(exc).__name__}: {exc}")

    import ssl
    import urllib.error
    import urllib.request

    ctx = None
    if insecure:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE

    req = urllib.request.Request(url, headers=BROWSER_HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            charset = resp.headers.get_content_charset() or "utf-8"
            body = resp.read(3_000_000).decode(charset, errors="replace")
            return _build_page(resp.geturl(), resp.status, body)
    except urllib.error.HTTPError as exc:
        # Keep the body — blocked/error pages still tell us what happened.
        try:
            body = exc.read(500_000).decode("utf-8", errors="replace")
        except Exception:
            body = ""
        page = _build_page(url, exc.code, body)
        page.error = f"HTTP {exc.code} {exc.reason}"
        return page
    except urllib.error.URLError as exc:
        reason = getattr(exc, "reason", exc)
        return Page(url=url, status=0, error=f"{type(reason).__name__}: {reason}")
    except Exception as exc:
        return Page(url=url, status=0, error=f"{type(exc).__name__}: {exc}")


def _build_page(url: str, status: int, html: str) -> Page:
    parser = _TextExtractor()
    try:
        parser.feed(html)
    except Exception:
        pass
    text = parser.text()
    if not text:  # last-resort strip
        text = re.sub(r"<[^>]+>", " ", html)
        text = re.sub(r"\s+", " ", text)
    return Page(url=url, status=status, html=html, text=text,
                title=parser.title, links=parser.links,
                forms=parser.forms, email_inputs=parser.email_inputs)


def crawl(start_url: str, max_pages: int = 8, delay: float = 0.4,
          verbose: bool = True, insecure: bool = False) -> List[Page]:
    """Fetch the homepage, then the highest-value internal pages."""
    if not urlparse(start_url).scheme:
        start_url = "https://" + start_url
    root = fetch(start_url, insecure=insecure)
    pages = [root]
    if verbose:
        status = root.error or f"{root.status}, {root.words} words"
        _log(f"fetched {root.url} ({status})")
    # Fall back to http:// if https failed outright.
    if root.status == 0 and start_url.startswith("https://"):
        alt = fetch("http://" + start_url[len("https://"):], insecure=insecure)
        if alt.status == 200 and alt.text:
            if verbose:
                _log(f"https failed, fell back to {alt.url}")
            root = alt
            pages = [root]
    if root.status != 200 or not root.text:
        return pages

    base = f"{urlparse(root.url).scheme}://{urlparse(root.url).netloc}"
    domain = urlparse(root.url).netloc.replace("www.", "")

    seen = {_norm(root.url)}
    candidates: List[Tuple[int, str]] = []
    for href in root.links:
        absolute = urljoin(root.url, href.split("#")[0].strip())
        p = urlparse(absolute)
        if p.scheme not in ("http", "https"):
            continue
        if domain not in p.netloc.replace("www.", ""):
            continue
        if _norm(absolute) in seen:
            continue
        if re.search(r"\.(pdf|zip|png|jpe?g|gif|svg|mp4|xml|json|css|js)$", p.path, re.I):
            continue
        score = _path_priority(p.path)
        if score:
            candidates.append((score, absolute))
            seen.add(_norm(absolute))

    for probe in PROBE_PATHS:
        u = base + probe
        if _norm(u) not in seen:
            candidates.append((_path_priority(probe) - 1, u))
            seen.add(_norm(u))

    candidates.sort(key=lambda t: -t[0])
    for _, url in candidates:
        if len(pages) >= max_pages:
            break
        time.sleep(delay)
        pg = fetch(url, insecure=insecure)
        if pg.status == 200 and pg.words > 40:
            pages.append(pg)
            if verbose:
                _log(f"fetched {pg.url} ({pg.status}, {pg.words} words)")
        elif verbose and pg.status not in (200, 404):
            _log(f"skipped {url} ({pg.status or pg.error})")
    return pages


def _norm(u: str) -> str:
    return u.rstrip("/").lower()


def _path_priority(path: str) -> int:
    path = path.lower()
    for i, key in enumerate(PRIORITY_PATHS):
        if key in path:
            return len(PRIORITY_PATHS) - i
    return 0


def _log(msg: str) -> None:
    print(f"  · {msg}", file=sys.stderr)


# ---------------------------------------------------------------------------
# 3. Matching helpers
# ---------------------------------------------------------------------------

_regex_cache: Dict[str, re.Pattern] = {}


def _phrase_regex(phrase: str) -> re.Pattern:
    if phrase not in _regex_cache:
        body = re.escape(phrase).replace(r"\ ", r"[\s\-]+")
        _regex_cache[phrase] = re.compile(rf"(?<!\w){body}(?!\w)", re.I)
    return _regex_cache[phrase]


@dataclass
class Match:
    term: str
    count: int
    snippet: str
    url: str


def _term_key(term: str) -> str:
    """Spelling variants share a key: lowercase, spaces and hyphens removed."""
    return re.sub(r"[\s\-]+", "", term.lower())


def find_terms(pages: List[Page], terms: Iterable[str]) -> List[Match]:
    """Return one Match per distinct term found, with an evidence snippet.

    Spelling variants of one term ("point-in-time" / "point in time",
    "on-call" / "oncall") count as one term, and a hit that matches more than
    one variant counts once. Before 2.0.2 each variant counted separately, so
    a page saying "point-in-time" scored two distinct signals.
    """
    groups: Dict[str, List[str]] = {}
    for term in terms:
        groups.setdefault(_term_key(term), []).append(term)
    found: Dict[str, Match] = {}
    for page in pages:
        text = page.text
        if not text:
            continue
        for variants in groups.values():
            starts: Dict[int, re.Match] = {}
            for term in variants:
                for m in _phrase_regex(term).finditer(text):
                    starts.setdefault(m.start(), m)
            if not starts:
                continue
            name = variants[0]
            if name in found:
                found[name].count += len(starts)
                continue
            m = starts[min(starts)]
            found[name] = Match(term=name, count=len(starts),
                                snippet=_snippet(text, m.start(), m.end()),
                                url=page.url)
    return sorted(found.values(), key=lambda m: -m.count)


def find_terms_in_context(pages: List[Page], mapping: Dict[str, List[str]],
                          window: int = 100) -> List[Match]:
    """Match a phrase only when a qualifying word appears nearby.

    Used for claims whose meaning depends on what they modify. "in minutes"
    next to "deploy" is a promise about ease; "in minutes" describing how long
    an automated workflow takes is just a latency figure.
    """
    found: Dict[str, Match] = {}
    for page in pages:
        text = page.text
        if not text:
            continue
        low = text.lower()
        for phrase, context_words in mapping.items():
            for m in _phrase_regex(phrase).finditer(text):
                # "we don't just X, we Y" is a brag wearing candour's clothes.
                if re.match(r"\s*just\b", text[m.end():m.end() + 8], re.I):
                    continue
                a = max(0, m.start() - window)
                b = min(len(text), m.end() + window)
                nearby = low[a:b]
                hit = next((w for w in context_words if w in nearby), None)
                if not hit:
                    continue
                if phrase in found:
                    found[phrase].count += 1
                    continue
                found[phrase] = Match(
                    term=f"{phrase} (near '{hit}')", count=1,
                    snippet=_snippet(text, m.start(), m.end()), url=page.url)
    return sorted(found.values(), key=lambda m: -m.count)


def find_published_price(pages: List[Page], window: int = 90) -> Optional[Match]:
    """Find a figure the vendor is charging, not one a customer saved.

    Shape-matching alone fails both ways: it missed Bentley's "$312.00 USD /
    12-month subscription" and it read Atlassian's "saving over $300,000 per
    year" — a customer's savings — as a published price.
    """
    for page in pages:
        text = page.text
        low = text.lower()
        for m in PRICE_AMOUNT.finditer(text):
            a, b = max(0, m.start() - window), min(len(text), m.end() + window)
            nearby = low[a:b]
            if any(w in nearby for w in NOT_PRICE_CONTEXT):
                continue
            hit = next((w for w in PRICE_CONTEXT if w in nearby), None)
            if hit:
                return Match(term=f"{m.group(0).strip()} (near '{hit}')", count=1,
                             snippet=_snippet(text, m.start(), m.end()), url=page.url)
    return None


def find_regex(pages: List[Page], patterns: Iterable[str]) -> List[Match]:
    out: List[Match] = []
    for page in pages:
        for pat in patterns:
            for m in re.finditer(pat, page.text, re.I):
                out.append(Match(term=m.group(0).strip(), count=1,
                                 snippet=_snippet(page.text, m.start(), m.end()),
                                 url=page.url))
    return out


def _snippet(text: str, start: int, end: int, pad: int = 70) -> str:
    a, b = max(0, start - pad), min(len(text), end + pad)
    s = text[a:b].replace("\n", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return ("…" if a > 0 else "") + s + ("…" if b < len(text) else "")


def contains_any(haystack: str, needles: Iterable[str]) -> List[str]:
    low = haystack.lower()
    return [n for n in needles if n.lower() in low]


def find_signatures(html: str, signatures: Iterable[str]) -> List[str]:
    """Match script/vendor signatures without matching inside ordinary words.

    Plain substring matching is wrong here: 'leadin' (the HubSpot popup script)
    matches inside 'leading companies', producing a phantom finding. Require a
    non-alphanumeric boundary on both sides.
    """
    low = html.lower()
    hits = []
    for sig in signatures:
        s = sig.lower()
        if re.search(rf"(?<![a-z0-9]){re.escape(s)}(?![a-z0-9])", low):
            hits.append(sig)
    return hits


# ---------------------------------------------------------------------------
# 4. Criteria scoring
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    label: str
    kind: str            # "plus" | "minus" | "note"
    detail: str
    evidence: List[Match] = field(default_factory=list)


@dataclass
class CriterionResult:
    key: str
    name: str
    weight: int
    score: float                       # 0-10
    findings: List[Finding] = field(default_factory=list)
    fixes: List[Tuple[float, str]] = field(default_factory=list)

    @property
    def weighted(self) -> float:
        return self.score / 10.0 * self.weight


class Scorer:
    """Accumulates a 0-10 score from a 5.0 baseline."""

    def __init__(self, key: str, name: str, weight: int, baseline: float = 5.0):
        self.res = CriterionResult(key=key, name=name, weight=weight, score=baseline)

    def plus(self, points: float, label: str, detail: str,
             evidence: Optional[List[Match]] = None):
        self.res.score += points
        self.res.findings.append(Finding(label, "plus", detail, evidence or []))

    def minus(self, points: float, label: str, detail: str,
              evidence: Optional[List[Match]] = None):
        self.res.score -= points
        self.res.findings.append(Finding(label, "minus", detail, evidence or []))

    def note(self, label: str, detail: str):
        self.res.findings.append(Finding(label, "note", detail))

    def fix(self, priority: float, text: str):
        self.res.fixes.append((priority, text))

    def done(self) -> CriterionResult:
        self.res.score = max(0.0, min(10.0, round(self.res.score, 2)))
        self.res.fixes.sort(key=lambda t: -t[0])
        return self.res


def per_1k(count: int, words: int) -> float:
    return (count / words * 1000) if words else 0.0


# -- C1: language that reflects real practitioner experience ----------------

def score_practitioner_language(pages: List[Page], words: int) -> CriterionResult:
    s = Scorer("practitioner_language", "Language reflects real practitioner experience", 23)

    prac = find_terms(pages, PRACTITIONER_TERMS)
    real = find_terms(pages, UNGLAMOROUS_REALITY)
    mktg = find_terms(pages, MARKETING_SPEAK)
    triv = find_terms(pages, TRIVIALIZING) + \
        find_terms_in_context(pages, TRIVIALIZING_IN_CONTEXT)

    if prac:
        pts = min(2.5, len(prac) * 0.22)
        s.plus(pts, "Practitioner vocabulary",
               f"{len(prac)} distinct insider terms "
               f"({per_1k(sum(m.count for m in prac), words):.1f} per 1k words)", prac[:6])
    else:
        s.minus(1.5, "No practitioner vocabulary",
                "Nothing a SOC analyst or detection engineer would recognize as their own language")
        s.fix(9, "Replace abstract category language with the words practitioners actually "
                 "use internally (triage, false positives, tuning, detection rules, on-call).")

    if real:
        pts = min(2.0, len(real) * 0.35)
        s.plus(pts, "Names the unglamorous reality",
               f"Acknowledges {len(real)} constraint(s) practitioners live with", real[:5])
    else:
        s.minus(1.5, "Reality never acknowledged",
                "No mention of alert fatigue, staffing, budget pressure, tool sprawl or toil")
        s.fix(9, "Name at least one unglamorous constraint out loud — alert fatigue, "
                 "headcount, flat budget, tool sprawl, questionnaire season.")

    if mktg:
        density = per_1k(sum(m.count for m in mktg), words)
        pts = min(3.0, len(mktg) * 0.3 + density * 0.4)
        s.minus(pts, "Marketing-speak",
                f"{len(mktg)} distinct filler phrases, {density:.1f} per 1k words", mktg[:6])
        s.fix(7, "Cut the superlative filler ('industry-leading', 'seamless', "
                 "'next-generation'). Each one costs credibility and says nothing.")

    if triv:
        pts = min(2.5, len(triv) * 0.45)
        s.minus(pts, "Pretends the problem is easy",
                f"{len(triv)} phrase(s) trivializing genuinely hard work", triv[:5])
        s.fix(8, "Stop promising 'minutes', 'one click' or 'no tuning'. Practitioners "
                 "know better and read it as a tell that you haven't done the job.")
    else:
        s.plus(0.5, "Doesn't trivialize", "No 'effortless / in minutes / zero config' claims")

    return s.done()


# -- C2: validates the frustration -----------------------------------------

def score_validates_frustration(pages: List[Page], words: int) -> CriterionResult:
    s = Scorer("validates_frustration", "Validates the frustration, not just the problem", 18)

    burned = find_terms(pages, BURNED_BEFORE)
    if burned:
        pts = min(3.5, len(burned) * 0.55)
        s.plus(pts, "Acknowledges prior burn",
               f"{len(burned)} signal(s) that past tooling disappointment is recognized", burned[:5])
    else:
        s.minus(2.0, "No acknowledgement of prior disappointment",
                "Nothing about shelfware, failed rollouts, broken integrations or "
                "why the problem stayed unsolved")
        s.fix(8, "Add a passage that names why this problem has resisted previous tools. "
                 "Buyers who've been burned need that before they'll hear the pitch.")

    home = pages[0] if pages else None
    if home and home.text:
        opening = " ".join(home.text.split()[:180])
        solves = re.search(
            r"\b(we (?:solve|deliver|provide|eliminate)|our platform (?:solves|delivers)|"
            r"the (?:only|first) platform|introducing)\b", opening, re.I)
        problem_first = bool(
            contains_any(opening, UNGLAMOROUS_REALITY + BURNED_BEFORE) or
            re.search(r"\b(problem|hard|struggle|broken|doesn'?t work|why)\b", opening, re.I))
        if solves and not problem_first:
            s.minus(2.0, "Leads with the solution",
                    "Opening copy claims to solve the problem before establishing that "
                    "it understands why the problem is hard",
                    [Match("opening", 1, opening[:220] + "…", home.url)])
            s.fix(7, "Rewrite the opening: earn the claim by describing the difficulty "
                     "first, then say what you do about it.")
        elif problem_first:
            s.plus(1.5, "Problem before pitch",
                   "Opening copy establishes the difficulty before the claim")

    empathy_voice = find_terms(pages, [
        "we get it", "sound familiar", "if you've ever", "you've probably",
        "we've been there", "our team ran a soc", "we were practitioners",
        "built by practitioners", "we felt this", "the reason this is hard",
    ])
    if empathy_voice:
        s.plus(min(1.5, len(empathy_voice) * 0.5), "Speaks from shared experience",
               "Copy positions the vendor as having lived the problem", empathy_voice[:4])

    return s.done()


# -- C3: respects their intelligence ---------------------------------------

def score_respects_intelligence(pages: List[Page], words: int) -> CriterionResult:
    s = Scorer("respects_intelligence", "Respects their intelligence", 18)

    fear = find_terms(pages, FEARMONGERING)
    urgency = find_terms(pages, MANUFACTURED_URGENCY)
    basic = find_terms(pages, OVER_EXPLAINING)
    segmented = find_terms(pages, AUDIENCE_SEGMENTATION)

    if fear:
        pts = min(4.0, len(fear) * 0.9)
        s.minus(pts, "Fear-mongering",
                f"{len(fear)} fear-based appeal(s)", fear[:5])
        s.fix(10, "Delete the fear appeals. Practitioners already know the threat "
                  "landscape; scaring them reads as a substitute for substance.")
    else:
        s.plus(1.5, "No fear-mongering", "Threat framing stays factual")

    if urgency:
        s.minus(min(2.0, len(urgency) * 0.7), "Manufactured urgency",
                f"{len(urgency)} artificial-urgency phrase(s)", urgency[:4])
        s.fix(6, "Drop the countdown-clock language — it signals a sales motion, "
                 "not a security one.")

    if basic:
        s.minus(min(2.0, len(basic) * 0.5), "Over-explains the basics",
                f"{len(basic)} passage(s) defining concepts a practitioner knows", basic[:4])
        s.fix(5, "Move 101-level definitions to a separate education/board track so "
                 "core product pages don't talk down to the buyer.")

    if segmented:
        s.plus(min(2.0, len(segmented) * 0.45), "Distinguishes audiences",
               f"{len(segmented)} signal(s) of role-specific paths (practitioner vs. exec/board)",
               segmented[:5])
    else:
        s.minus(1.0, "One-size-fits-all voice",
                "No visible distinction between the practitioner audience and the "
                "executive/board audience")
        s.fix(7, "Split the narrative: a technical path for the people who'll operate it "
                 "and an outcome path for the people who'll fund it. Make the split visible.")

    return s.done()


# -- C4: organizational context --------------------------------------------

def score_org_context(pages: List[Page], words: int) -> CriterionResult:
    s = Scorer("org_context", ORG_CONTEXT_LABEL, 18)

    org = find_terms(pages, ORG_CONTEXT)
    if org:
        pts = min(4.0, len(org) * 0.32)
        s.plus(pts, ORG_CONTEXT_POSITIVE,
               f"{len(org)} reference(s) to legal, finance, procurement, board or audit", org[:6])
    else:
        s.minus(2.5, "Security in a vacuum",
                "No acknowledgement that buying and running this involves legal, "
                "finance, procurement or the board")
        s.fix(9, "Address the parts of the deal that aren't technical: security "
                 "questionnaires, redlines, procurement timelines, budget justification.")

    selling_up = find_terms(pages, [
        "justify the spend", "justify the investment", "make the case",
        "business case", "board deck", "board-ready", "report to the board",
        "sell it internally", "get buy-in", "executive summary",
        "roi calculator", "cost justification", "budget request",
    ])
    if selling_up:
        s.plus(min(2.0, len(selling_up) * 0.6), "Helps them sell upward",
               "Provides material for justifying the investment internally", selling_up[:4])
    else:
        s.fix(6, "Give buyers something to forward upward — a one-page business case, "
                 "board-ready summary, or ROI framing they can reuse.")

    procurement = find_terms(pages, [
        "procurement", "security questionnaire", "vendor review", "msa",
        "dpa", "redlines", "trust center", "soc 2 report", "purchase order",
        "how to buy", "buying process", "contract",
    ])
    if procurement:
        s.plus(min(1.5, len(procurement) * 0.4), "Procurement friction addressed",
               "Names the paperwork path, not just the technical fit", procurement[:4])

    return s.done()


# -- C5: proof over claims --------------------------------------------------

def score_proof(pages: List[Page], words: int) -> CriterionResult:
    s = Scorer("proof", "Proof over claims", 23)

    quant = find_regex(pages, QUANT_PATTERNS)

    # A zero is not a quantified outcome. Scroll-triggered count-up animations
    # ship `0`, `0%` or `$0` in the served markup and write the real value in
    # only after the section scrolls into view — five of nine vendors assessed
    # do this. Before this guard, those placeholders were being CREDITED as
    # proof: a vendor whose best figures were invisible to every text reader
    # scored higher on "quantified outcomes" than one with no figures at all.
    # Fragmented markup makes it worse: `$<span>0</span>` reaches the text
    # stream as "$ 0", so the separator has to be optional here.
    ZERO_PLACEHOLDER = re.compile(
        r"^(?:[$£€]\s*)?0(?:[.,]0+)?\s*(?:%|[kmb]\b|\+)?$", re.I)
    dropped = [m for m in quant if ZERO_PLACEHOLDER.match(m.term.strip())]
    quant = [m for m in quant if not ZERO_PLACEHOLDER.match(m.term.strip())]

    uniq_quant = {m.term.lower(): m for m in quant}
    if dropped:
        s.minus(1.0, "Figures render as zero",
                f"{len(dropped)} headline figure(s) reach the text stream as a "
                f"placeholder zero — a count-up animation that never ran. Not "
                f"counted as proof, because no text reader ever sees the number",
                dropped[:4])
    if uniq_quant:
        pts = min(3.0, len(uniq_quant) * 0.25)
        s.plus(pts, "Quantified outcomes",
               f"{len(uniq_quant)} distinct numeric claim(s)", list(uniq_quant.values())[:6])
    else:
        s.minus(2.5, "No quantified outcomes",
                "Claims are adjectival; no numbers a buyer could test or repeat")
        s.fix(10, "Replace adjectives with measured outcomes ('cut vendor review from "
                  "14 days to 4') — the single highest-leverage change for credibility.")

    quotes: List[Match] = []
    attributed = 0
    polished = 0
    for page in pages:
        for m in QUOTE_PATTERN.finditer(page.text):
            body = m.group(1)
            tail = page.text[m.end(): m.end() + 160]
            quotes.append(Match("quote", 1, _snippet(page.text, m.start(), m.end(), 10), page.url))
            if TITLE_PATTERN.search(tail) or TITLE_PATTERN.search(body):
                attributed += 1
            if re.search(r"\b(game.?changer|best decision|hands down|absolutely love|"
                         r"couldn'?t be happier|blown away|no.?brainer|10x)\b", body, re.I):
                polished += 1
    if quotes:
        ratio = attributed / len(quotes)
        if ratio >= 0.5:
            s.plus(1.5, "Attributed customer voices",
                   f"{attributed}/{len(quotes)} quotes carry a real name/role", quotes[:3])
        else:
            s.minus(1.0, "Thin attribution",
                    f"Only {attributed}/{len(quotes)} quotes are tied to an identifiable role",
                    quotes[:3])
            s.fix(6, "Attribute testimonials to a named person and role. Anonymous "
                     "praise reads as manufactured.")
        if polished:
            s.minus(min(1.5, polished * 0.6), "Over-polished testimonials",
                    f"{polished} quote(s) use marketing superlatives rather than "
                    f"how a practitioner talks")
            s.fix(5, "Use quotes that sound like speech — specific, slightly awkward, "
                     "outcome-anchored — not 'game-changer'.")
    else:
        s.minus(1.5, "No customer voices", "No quoted customers found on crawled pages")
        s.fix(7, "Add customer voices with names, roles and specifics.")

    honest = find_terms(pages, HONESTY_MARKERS) + \
        find_terms_in_context(pages, HONESTY_IN_CONTEXT)
    if honest:
        s.plus(min(2.5, len(honest) * 0.4), "Honest about scope",
               f"{len(honest)} signal(s) of limits, roadmap gaps or transparency", honest[:5])
    else:
        s.minus(1.5, "No stated limits",
                "Nothing about what the product doesn't do, known gaps, or who it isn't for")
        s.fix(8, "Publish a 'what we don't do / who this isn't for' section. Stating "
                 "limits is the cheapest credibility you can buy.")

    adjectives = find_terms(pages, MARKETING_SPEAK + [
        "powerful", "comprehensive", "advanced", "intelligent", "smart",
        "complete visibility", "total protection", "enterprise-grade",
    ])
    adj_count = sum(m.count for m in adjectives)
    ratio = adj_count / max(1, len(uniq_quant))
    if adj_count and ratio > 6:
        s.minus(min(2.0, ratio * 0.12), "Adjectives outrun evidence",
                f"{adj_count} superlative uses vs. {len(uniq_quant)} numeric claims "
                f"({ratio:.1f}:1)", adjectives[:5])

    return s.done()


# -- C6: design & UX signals ------------------------------------------------

def score_design_ux(pages: List[Page], words: int) -> CriterionResult:
    s = Scorer("design_ux", "Design and UX signals", 15)

    # Structural checks (does /docs or /pricing exist?) are only meaningful when
    # we actually crawled a live site. Page COUNT is the wrong test: five saved
    # files still can't tell us whether /docs exists, and treating that as a
    # crawl produces false "no documentation" findings on sites that publish it.
    crawled = any(p.url.startswith("http") for p in pages)
    if not crawled:
        s.note("Offline mode",
               "Structural checks (docs, pricing, gating) are inferred from copy only — "
               "crawl the live site for the full picture")

    doc_pages = [p for p in pages
                 if re.search(r"/(docs|documentation|developer|api|reference|guide)",
                              p.path) and p.status == 200]
    open_docs = [p for p in doc_pages if p.words > 300 and p.email_inputs == 0]
    doc_mentions = find_terms(pages, ["documentation", "api reference", "developer guide",
                                      "docs", "quickstart", "read the docs",
                                      "developer hub", "help center", "developer portal",
                                      "knowledge base", "support center", "api docs"])
    if open_docs:
        s.plus(2.5, "Documentation is open",
               f"{len(open_docs)} ungated doc page(s) with real content "
               f"(e.g. {open_docs[0].url})")
    elif doc_pages:
        s.minus(1.5, "Docs exist but appear gated",
                f"Doc page(s) found but short or fronted by a form: {doc_pages[0].url}")
        s.fix(8, "Ungate the technical documentation. Practitioners self-educate before "
                 "they'll ever talk to sales.")
    elif crawled:
        s.minus(2.0, "No reachable documentation",
                "No /docs, /api or developer reference found from the homepage or common paths")
        s.fix(9, "Publish public documentation. Its absence is read as 'you have to "
                 "talk to sales to learn anything'.")
    elif doc_mentions:
        s.plus(1.0, "Documentation referenced",
               "Copy points to docs/API reference (existence not verified in this mode)",
               doc_mentions[:3])
    else:
        s.minus(1.0, "No documentation referenced", "Copy never points to technical docs")
        s.fix(9, "Publish public documentation. Its absence is read as 'you have to "
                 "talk to sales to learn anything'.")

    html_all = "\n".join(p.html for p in pages)
    popups = sorted(set(find_signatures(html_all, POPUP_SIGNATURES)))
    timed_modal = re.search(
        r"setTimeout\s*\([^)]{0,120}(modal|popup|overlay|dialog|lightbox)", html_all, re.I)
    if popups or timed_modal:
        pts = min(2.5, len(popups) * 0.6 + (1.2 if timed_modal else 0))
        detail = ", ".join(popups[:5]) or "timed modal trigger"
        s.minus(pts, "Interruption tooling detected", f"Found: {detail}")
        s.fix(6, "Remove the timed/exit-intent modal. Interrupting someone reading your "
                 "docs is the fastest way to signal you don't respect their time.")
    else:
        s.plus(1.0, "No interruption tooling",
               "No exit-intent, timed modal or chat-nag library detected")

    demo = find_terms(pages, DEMO_GATE_TERMS)
    demo_count = sum(m.count for m in demo)
    demo_density = per_1k(demo_count, words)
    self_ed = find_terms(pages, SELF_EDUCATION)
    pricing = [p for p in pages if "pricing" in p.path or "plans" in p.path]
    priced = [p for p in pricing if re.search(r"[$€£]\s?\d", p.text)]

    inline_price = find_published_price(pages)
    if priced:
        s.plus(1.5, "Pricing is visible", f"Numeric pricing published at {priced[0].url}")
    elif pricing:
        s.minus(1.0, "Pricing page without prices",
                f"{pricing[0].url} exists but shows no numbers")
        s.fix(6, "Publish real pricing or at least a band. 'Contact us' pricing adds "
                 "a procurement step buyers resent.")
    elif inline_price:
        s.plus(1.5, "Pricing stated in copy",
               f"Published price found: {inline_price.term}", [inline_price])
    elif crawled:
        s.minus(1.0, "No pricing page", "No pricing or plans page found")
        s.fix(7, "Add a pricing page. Even ranges beat forcing a sales call to learn cost.")
    else:
        s.minus(0.5, "No pricing stated", "No numeric pricing appears in this document")
        s.fix(7, "Add a pricing page. Even ranges beat forcing a sales call to learn cost.")

    if demo_density > 6:
        s.minus(min(2.0, demo_density * 0.15), "Demo-gated experience",
                f"{demo_count} demo/contact-sales CTAs ({demo_density:.1f} per 1k words) — "
                f"the site funnels to sales rather than to understanding")
        s.fix(7, "Balance the CTAs: for every 'book a demo', offer a way to learn or "
                 "try without talking to anyone.")
    elif demo_count:
        s.note("Demo CTAs", f"{demo_count} demo/contact CTAs ({demo_density:.1f} per 1k words) — reasonable")

    trial = find_terms(pages, ["free trial", "free tier", "start free", "sandbox",
                               "open source", "self-serve", "try it free", "playground",
                               "community edition"])
    if trial:
        s.plus(min(1.5, len(trial) * 0.5), "Self-service path exists",
               f"{len(trial)} signal(s) of trying before talking to sales", trial[:4])
    else:
        s.fix(6, "Offer a trial, sandbox, or open-source component so practitioners can "
                 "evaluate before entering a sales cycle.")

    if len(self_ed) >= 6:
        s.plus(1.0, "Rich self-education surface",
               f"{len(self_ed)} self-serve learning signals", self_ed[:5])

    gate_forms = sum(p.email_inputs for p in pages)
    if gate_forms > max(3, len(pages)):
        s.minus(min(1.5, gate_forms * 0.15), "Heavy form gating",
                f"{gate_forms} email-capture fields across {len(pages)} pages")

    return s.done()


CRITERIA_FUNCS = [
    score_practitioner_language,
    score_validates_frustration,
    score_respects_intelligence,
    score_org_context,
    score_proof,
]

# score_design_ux is deliberately NOT in this list.
#
# This instrument scores WORDS: whether the copy was written for the
# practitioner who has to live with the product. "Design and UX signals" scored
# something else — whether pricing sits in extractable text, whether docs are
# reachable, whether the page ships popup and modal tooling. Those are
# implementation facts, they are measured by reading markup rather than prose,
# and ai_readiness.py already owns that territory. Keeping them here meant two
# instruments reported on the same evidence and a copy score moved when a
# developer changed a template.
#
# The function is retained, unregistered, so the checks can be ported to
# ai_readiness.py without being rewritten from scratch. Do not re-register it.
# Weights were rescaled from 85 to 100 across the five that remain, holding the
# original 20:15 ratio (20->23, 15->18).


# ---------------------------------------------------------------------------
# 5. Report assembly
# ---------------------------------------------------------------------------

@dataclass
class Report:
    target: str
    pages: List[Page]
    criteria: List[CriterionResult]

    @property
    def total(self) -> float:
        return round(sum(c.weighted for c in self.criteria), 1)

    @property
    def grade(self) -> str:
        t = self.total
        return ("A" if t >= 85 else "B" if t >= 75 else "C" if t >= 62
                else "D" if t >= 50 else "F")

    @property
    def verdict(self) -> str:
        t = self.total
        if t >= 85:
            return ("A practitioner would read this and think 'this company gets what "
                    "my day actually looks like.'")
        if t >= 75:
            return ("Mostly credible to a practitioner, with a few passages that still "
                    "read like they were written for the CEO.")
        if t >= 62:
            return ("Half-and-half. A practitioner would find something real here but "
                    "would have to wade through marketing to reach it.")
        if t >= 50:
            return ("This reads like it was written for the buyer's boss. A practitioner "
                    "would skim it and go look for the docs.")
        return ("A practitioner would bounce. The copy checks marketing boxes and shows "
                "little evidence of knowing the job.")

    def top_fixes(self, n: int = 8) -> List[Tuple[float, str, str]]:
        out: List[Tuple[float, str, str]] = []
        for c in self.criteria:
            deficit = (10 - c.score) / 10
            for pri, text in c.fixes:
                out.append((round(pri * (0.5 + deficit) * (c.weight / 20), 2), c.name, text))
        out.sort(key=lambda t: -t[0])
        seen, uniq = set(), []
        for item in out:
            if item[2] in seen:
                continue
            seen.add(item[2])
            uniq.append(item)
        return uniq[:n]

    def to_dict(self) -> dict:
        return {
            "target": self.target,
            "version": __version__,
            "total_score": self.total,
            "grade": self.grade,
            "verdict": self.verdict,
            "pages_analyzed": [
                {"url": p.url, "status": p.status, "words": p.words, "title": p.title}
                for p in self.pages
            ],
            "criteria": [
                {
                    "key": c.key,
                    "name": c.name,
                    "weight": c.weight,
                    "score_out_of_10": c.score,
                    "weighted_points": round(c.weighted, 2),
                    "findings": [
                        {
                            "label": f.label,
                            "kind": f.kind,
                            "detail": f.detail,
                            "evidence": [
                                {"term": m.term, "count": m.count,
                                 "snippet": m.snippet, "url": m.url}
                                for m in f.evidence
                            ],
                        }
                        for f in c.findings
                    ],
                }
                for c in self.criteria
            ],
            "priority_fixes": [
                {"priority": p, "criterion": c, "recommendation": t}
                for p, c, t in self.top_fixes(10)
            ],
        }


def diagnose(pages: List[Page]) -> str:
    """Explain why a crawl produced nothing usable, with a concrete next step."""
    L = ["", "  No readable pages were retrieved.", ""]
    for p in pages:
        detail = p.error or f"HTTP {p.status}"
        L.append(f"    {p.url}  →  {detail} ({p.words} words of text)")
    L.append("")

    errs = " ".join((p.error or "") for p in pages).lower()
    statuses = {p.status for p in pages}
    root = pages[0] if pages else None

    # Order matters: connection-level failures first, since their error text can
    # contain HTTP-looking substrings (e.g. a proxy reporting "403 Forbidden").
    if any(k in errs for k in ("nodename", "name or service", "getaddrinfo",
                               "no address associated", "name resolution")):
        L += ["  Cause: DNS lookup failed — the domain didn't resolve.",
              "  Check the spelling, or your network/VPN connection."]
    elif "proxy" in errs:
        L += ["  Cause: a proxy rejected the request. If you're on a corporate network",
              "  or VPN, it may be blocking scripted traffic.",
              "",
              "  Fix:  try off-VPN, or save the page from your browser and run:",
              "        python3 empathy_eval.py --file saved.html"]
    elif "certificate" in errs or "ssl" in errs or "tlsv" in errs:
        L += ["  Cause: TLS certificate verification failed. This is usually a local",
              "  Python setup issue on macOS, not a problem with the site.",
              "",
              "  Fix:  /Applications/Python\\ 3.x/Install\\ Certificates.command",
              "    or: python3 -m pip install --upgrade certifi requests",
              "    or: rerun with --insecure to skip verification (diagnostic only)"]
    elif "timed out" in errs or "timeout" in errs:
        L += ["  Cause: the request timed out. The site may be slow, or a proxy/VPN",
              "  may be interfering. Try again, or raise --delay."]
    elif "refused" in errs:
        L += ["  Cause: the connection was refused — nothing is listening on that",
              "  host/port. Check the URL and whether the site is up."]
    elif 403 in statuses or 429 in statuses:
        L += ["  Cause: the site returned 403/429 — bot protection (Cloudflare, Akamai,",
              "  PerimeterX) is blocking a scripted request. No user-agent will",
              "  reliably get past it.",
              "",
              "  Fix:  open the site in your browser, File > Save Page As > 'Web Page,",
              "  Complete', then run:  python3 empathy_eval.py --file saved.html"]
    elif 404 in statuses and statuses <= {404}:
        L += ["  Cause: the URL 404'd. Check for a typo or a missing subdomain",
              "  (some sites only serve www.)."]
    elif statuses and max(statuses) >= 500:
        L += ["  Cause: the site returned a server error. Try again shortly."]
    elif root and root.status == 200 and root.words < 50:
        L += ["  Cause: the page loaded but contains almost no text — it's rendered",
              "  client-side by JavaScript, which this tool can't execute.",
              "",
              "  Fix:  open the site in your browser, File > Save Page As > 'Web Page,",
              "  Complete', then run:  python3 empathy_eval.py --file saved.html"]
    else:
        L += ["  Try:  --insecure  (if this looks like a TLS error above)",
              "        --file saved.html  (save the page from your browser instead)",
              "        checking the URL in a browser first"]
    L.append("")
    return "\n".join(L)


def evaluate(pages: List[Page], target: str) -> Report:
    good = [p for p in pages if p.status == 200 and p.text and p.words >= 25]
    if not good:
        raise SystemExit(diagnose(pages))
    words = sum(p.words for p in good)
    criteria = [fn(good, words) for fn in CRITERIA_FUNCS]
    return Report(target=target, pages=good, criteria=criteria)


# ---------------------------------------------------------------------------
# 6. Rendering
# ---------------------------------------------------------------------------

BAR_W = 24
USE_COLOR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def _bar(score: float) -> str:
    filled = int(round(score / 10 * BAR_W))
    color = "32" if score >= 7.5 else "33" if score >= 5 else "31"
    return _c(color, "█" * filled) + _c("90", "░" * (BAR_W - filled))


def render_terminal(rep: Report, explain: bool = False) -> str:
    L: List[str] = []
    add = L.append
    add("")
    add(_c("1", f"  EMPATHY INDICATOR  ·  {rep.target}"))
    add(_c("90", f"  {len(rep.pages)} pages · "
                 f"{sum(p.words for p in rep.pages):,} words analyzed · "
                 f"profile: {ACTIVE_PROFILE}"))
    add("")
    add(f"  {_c('1', f'{rep.total:.1f}/100')}   grade {_c('1', rep.grade)}")
    add("")
    for line in textwrap.wrap(rep.verdict, 76):
        add(_c("90", "  " + line))
    add("")
    add(_c("90", "  " + "─" * 74))
    for c in rep.criteria:
        add("")
        add(f"  {_bar(c.score)}  {c.score:>4.1f}/10   {_c('1', c.name)} "
            f"{_c('90', f'(weight {c.weight})')}")
        for f in c.findings:
            mark = {"plus": _c("32", "+"), "minus": _c("31", "−"), "note": _c("90", "·")}[f.kind]
            add(f"      {mark} {f.label}: {f.detail}")
            if explain:
                for m in f.evidence[:4]:
                    add(_c("90", f"          “{m.snippet}”"))
                    add(_c("90", f"           {m.url}"))
    add("")
    add(_c("90", "  " + "─" * 74))
    add("")
    add(_c("1", "  PRIORITY FIXES"))
    for i, (_, crit, text) in enumerate(rep.top_fixes(8), 1):
        wrapped = textwrap.wrap(text, 68)
        add(f"   {i}. {wrapped[0]}")
        for cont in wrapped[1:]:
            add(f"      {cont}")
        add(_c("90", f"      → {crit}"))
    add("")
    return "\n".join(L)


def render_markdown(rep: Report, explain: bool = True) -> str:
    L = [f"# Empathy Indicator report — {rep.target}", "",
         f"**Score: {rep.total:.1f}/100 (grade {rep.grade})**", "",
         f"> {rep.verdict}", "",
         f"Analyzed {len(rep.pages)} pages, "
         f"{sum(p.words for p in rep.pages):,} words, on "
         f"{time.strftime('%Y-%m-%d')}.", "",
         "## Scorecard", "",
         "| Criterion | Score | Weight | Points |",
         "|---|---:|---:|---:|"]
    for c in rep.criteria:
        L.append(f"| {c.name} | {c.score:.1f}/10 | {c.weight} | {c.weighted:.1f} |")
    L.append(f"| **Total** | | **100** | **{rep.total:.1f}** |")
    L.append("")
    L.append("## Findings")
    for c in rep.criteria:
        L += ["", f"### {c.name} — {c.score:.1f}/10", ""]
        for f in c.findings:
            mark = {"plus": "✅", "minus": "⚠️", "note": "ℹ️"}[f.kind]
            L.append(f"- {mark} **{f.label}** — {f.detail}")
            if explain:
                for m in f.evidence[:4]:
                    L.append(f"  - `{m.term}` · “{m.snippet}” — [{_short(m.url)}]({m.url})")
    L += ["", "## Priority fixes", ""]
    for i, (_, crit, text) in enumerate(rep.top_fixes(10), 1):
        L.append(f"{i}. {text} _({crit})_")
    L += ["", "## Pages analyzed", ""]
    for p in rep.pages:
        L.append(f"- [{_short(p.url)}]({p.url}) — {p.words:,} words")
    L.append("")
    return "\n".join(L)


def _short(url: str) -> str:
    p = urlparse(url)
    return (p.netloc + p.path).rstrip("/") or url


# ---------------------------------------------------------------------------
# 7. CLI
# ---------------------------------------------------------------------------

def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        prog="empathy_eval",
        description="Score a cybersecurity website on practitioner empathy.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            examples:
              empathy_eval.py https://vendor.com
              empathy_eval.py https://vendor.com --max-pages 12 --explain
              empathy_eval.py --file saved_homepage.html --file pricing.html
              empathy_eval.py https://vendor.com --markdown report.md --json report.json
        """),
    )
    ap.add_argument("url", nargs="?", help="site to evaluate")
    ap.add_argument("--file", action="append", default=[],
                    help="evaluate a local HTML file instead (repeatable)")
    ap.add_argument("--max-pages", type=int, default=8,
                    help="max pages to crawl (default 8)")
    ap.add_argument("--delay", type=float, default=0.4,
                    help="seconds between requests (default 0.4)")
    ap.add_argument("--explain", action="store_true",
                    help="print evidence snippets for every finding")
    ap.add_argument("--json", metavar="PATH", help="write JSON report")
    ap.add_argument("--markdown", metavar="PATH", help="write Markdown report")
    ap.add_argument("--quiet", action="store_true", help="suppress crawl log")
    ap.add_argument("--insecure", action="store_true",
                    help="skip TLS certificate verification (diagnostic use only)")
    ap.add_argument("--profile", default="security",
                    help="industry vocabulary to score against (default: security)")
    ap.add_argument("--list-profiles", action="store_true",
                    help="show available profiles and exit")
    ap.add_argument("--version", action="version", version=__version__)
    ap.add_argument("--self-test", action="store_true",
                    help="run the role-lexicon and criteria-weight regression checks")
    args = ap.parse_args(argv)

    if args.self_test:
        return self_test()

    if args.list_profiles:
        print("\n  Available profiles:\n")
        for name, label in sorted(available_profiles().items()):
            print(f"    {name:<14} {label}")
        print("\n  Usage:  empathy_eval.py <url> --profile devtools\n")
        return 0

    if not args.url and not args.file:
        ap.error("provide a URL or at least one --file")

    load_profile(args.profile)

    if args.file:
        pages = []
        for path in args.file:
            with open(path, "r", encoding="utf-8", errors="replace") as fh:
                pages.append(_build_page("file://" + os.path.abspath(path), 200, fh.read()))
        target = args.url or ", ".join(os.path.basename(f) for f in args.file)
    else:
        if not args.quiet:
            print(_c("90", "  crawling…"), file=sys.stderr)
        pages = crawl(args.url, max_pages=args.max_pages, delay=args.delay,
                      verbose=not args.quiet, insecure=args.insecure)
        target = pages[0].url if pages else args.url

    rep = evaluate(pages, target)
    print(render_terminal(rep, explain=args.explain))

    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(rep.to_dict(), fh, indent=2)
        print(f"  JSON written to {args.json}")
    if args.markdown:
        with open(args.markdown, "w", encoding="utf-8") as fh:
            fh.write(render_markdown(rep))
        print(f"  Markdown written to {args.markdown}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
