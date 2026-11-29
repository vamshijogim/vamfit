# -*- coding: utf-8 -*-
"""One-time patch (2026-11-29): replace the 3-option / 8-week loop with research-based planned variation.
Main lifts (Anchor) hold for a 4-week block so weight can go up, then rotate (pools of 4 = a new main lift
every block, the same one returns after 16 weeks). All other slots rotate WEEKLY from pools of 5-6, with
offsets so whole days don't repeat for months. Week 4 of each block = deload (one set fewer, ~20% lighter).
Evidence: Kassiano et al. 2022 (JSCR) systematic review - planned variation helps, excessive rotation of the
main lifts hurts; ACSM 2026 resistance-training position stand - every major muscle 2x/week, ~10 sets/muscle/week,
some fast-up power work; Edwards et al. 2023 (BJSM) - isometric wall squat best for resting BP."""
import os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "plan_library.py")
s = open(p, encoding="utf-8").read()
assert "def pick_slot" not in s, "already patched"
shutil.copy(p, os.path.join(HERE, "plan_library.before-step6.py"))
a = s.index("# Each day: list of sections (title, [moves]).")
b = s.index("YOGA = {")
new = open(os.path.join(HERE, "_step6_block.py"), encoding="utf-8").read()
s = s[:a] + new + "\n\n" + s[b:]
open(p, "w", encoding="utf-8").write(s)
os.remove(os.path.join(HERE, "_step6_block.py"))
print("patched plan_library.py")
