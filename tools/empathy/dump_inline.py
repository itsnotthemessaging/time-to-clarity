import ast, json
src = open("empathy_eval.py").read(); tree = ast.parse(src)
want = {"score_practitioner_language","score_validates_frustration","score_respects_intelligence","score_org_context","score_proof"}
out = {}
for fn in tree.body:
    if isinstance(fn, ast.FunctionDef) and fn.name in want:
        lists = []
        for node in ast.walk(fn):
            if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "find_terms" and len(node.args) == 2:
                a = node.args[1]
                if isinstance(a, ast.List):
                    lists.append(ast.literal_eval(a))
                elif isinstance(a, ast.BinOp) and isinstance(a.right, ast.List):   # MARKETING_SPEAK + [...]
                    lists.append({"plus": ast.literal_eval(a.right)})
        regs = [n.value for n in ast.walk(fn) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                and any(c in n.value for c in "\\(^[")]
        out[fn.name] = {"lists": lists, "regex_like": regs}
qp = [n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "QUOTE_PATTERN"][0]
out["QUOTE_PATTERN"] = qp.value.args[0].value
json.dump(out, open("inline.json", "w"), indent=1)
for k, v in out.items():
    print(k, v if isinstance(v, str) else ([len(l) if isinstance(l, list) else ("plus", len(l["plus"])) for l in v["lists"]], v["regex_like"]))
