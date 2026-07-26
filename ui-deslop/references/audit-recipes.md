# Audit recipes

Grep commands that locate each pattern in a codebase. Numbers match the pattern
index in `SKILL.md` and the sections in `references/patterns.md`.


Fast greps to locate tells in a codebase. Adjust for the stack; these assume
Tailwind-ish classes plus plain CSS.

```bash
# 2  glow orbs / gradient sweeps
grep -rnE "blur-(2xl|3xl)|linear-gradient\(.*#(6366f1|8b5cf6|ec4899)" src/
# 3  glassmorphism (then check each: does content slide under it?)
grep -rn "backdrop-blur\|backdrop-filter" src/
# 4  emoji in UI (exclude plain-text payloads)
grep -rnP "[\x{2728}\x{1F680}\x{1F4A1}\x{2705}]" src/
# 7  shadow spread — how many levels, on what?
grep -rhoE "shadow-(sm|md|lg|xl|2xl)" src/ | sort | uniq -c | sort -rn
# 10 radius soup — count distinct values
grep -rhoE "rounded-(none|sm|md|lg|xl|2xl|3xl|full)" src/ | sort | uniq -c | sort -rn
# 14 card hover lift/scale
grep -rn -A4 -E "\.[a-z-]*card[a-z-]*:hover" src/ | grep -E "transform: *(translateY|scale)"
grep -rn "hover:scale-\|hover:-translate\|group-hover:scale-" src/
# 15 colored left stripe (verify it's a box, not a divider!)
grep -rnE "border-(left|[tblr])-?(2|3|4|\[[0-9]+px\])" src/
# 16 universal fade-up entrance
grep -rn -B2 "translateY(1[0-9]px)\|translateY(2[0-9]px)" src/ | grep -i "keyframes\|opacity"
# 18 variant soup — near-identical class strings
grep -rhoE "border-accent/[0-9]+" src/ | sort | uniq -c
# 20 placeholder content
grep -rniE "lorem ipsum|placeholder|enable: *false" src/
```

