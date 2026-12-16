import json, os, sys, time
cmd, flags = sys.argv[1], sys.argv[2:]
t = os.environ["TARGET"]
env = {"d": "dev", "v": "val", "p": "prod"}[t[-1]] if t.startswith("sub-") else t
inp = json.loads(os.environ["OUTCOMES"] or "{}")
outcome = inp.get(env, "none")
print(f"fake engine: {cmd} {env} outcome={outcome} flags={flags}")
if cmd == "plan":
    if outcome == "refuse":
        print("Safety: would remove 40 grants"); sys.exit(1)
    if outcome == "changes":
        print("  + grant something"); sys.exit(2 if "--detailed-exitcode" in flags else 0)
    print("No changes: the installation matches the files."); sys.exit(0)
if cmd == "apply":
    if outcome == "refuse" and os.environ.get("ALLOW_MASS_REMOVAL") != "true":
        print("Nothing applied."); sys.exit(1)
    time.sleep(int(inp.get("apply_sleep") or 0)); print("applied"); sys.exit(0)
sys.exit(0)
