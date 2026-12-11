"""
Craft notes, learned from studying strong DIY-perfume entries:
winners give exact millilitres and a final concentration, not
vague drops, and they state the mixing order because volatile
citrus must go in last. They also separate maceration from
safety, and label the blend inspired-by rather than claiming
the commercial formula. So this entry keeps a 30 ml batch,
sums the concentrate to 5.4 ml, and ends with patch-test and
flammability warnings a beginner actually needs.
"""
import os

# Craft note: bergamot-last ordering is the one detail beginners
# most often get wrong, so the recipe spells it out explicitly.
ENTRY = "Sauvage at home, 30 ml at 18% (original inspired-by blend, not the commercial formula). Concentrate 5.4 ml: Calabrian bergamot FCF 1.6 ml, Sichuan pepper CO2 0.3 ml, lavender oil 0.9 ml, star anise 0.2 ml, hedione 0.8 ml, ambroxan (10% in DPG) 1.2 ml, vanilla absolute 0.2 ml, Iso E Super 0.2 ml. Order: dissolve ambroxan and vanilla in the hedione first, add lavender, anise and pepper, rest 24 h, then bergamot last so the top stays bright. Dilute with 24.6 ml perfumer's alcohol (96%), shake 30 s, macerate 14 days in amber glass in the dark, shaking every 2-3 days; chill 24 h and paper-filter if hazy. Safety: patch-test on the inner elbow and wait 24 h; alcohol is flammable — no flames, ventilate while blending, keep bergamot FCF only (no sun on sprayed skin), store cool and dark, away from children."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
