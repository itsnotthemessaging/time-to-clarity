import json
core = open("empathy_core.js").read()
lex = open("lexicons.json").read(); inl = open("inline.json").read()
open("empathy_bundle.js","w").write(core.replace("const LEX = __LEX__;", "const LEX = " + lex + ";").replace("const INL = __INLINE__;", "const INL = " + inl + ";"))
print("bundle bytes", len(open("empathy_bundle.js").read()))
