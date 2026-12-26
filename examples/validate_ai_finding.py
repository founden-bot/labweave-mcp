"""Example: turn a computational prediction into a wet-lab validation plan and CSV budget table."""

from labweave import plan_validation

brief = (
    "A generative model proposes a nanobody targeting HER2 extracellular domain "
    "with predicted low-nanomolar affinity. We want recombinant expression, SPR kinetics, "
    "and cell-based binding validation."
)

plan = plan_validation(brief)
print("Finding:", plan["restatement"])
for i, step in enumerate(plan["steps"], start=1):
    price = step["price"]["primary"] if step.get("price") else "Quote on request"
    turn = step["turnaround"]["primary"] if step.get("turnaround") else "On quote"
    print(f"{i}. {step['title']} -> {step['serviceTitle']} | {price} | {turn}")
    print(f"   Labs: {', '.join(l['name'] for l in step['labs'])}")
    print(f"   Quotes: https://labweave.co{step['quoteHref']}")
