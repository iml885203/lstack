# Replay the delivery scenarios

Run `python3 examples/check_scenarios.py` with Git and a writable temporary directory. On managed hosts set TMPDIR to the approved task scratch. The scenarios use disposable Git history, a local PR record fixture and a directory standing in for a test environment.

| Scenario | Task → endpoint | Evidence to inspect |
| --- | --- | --- |
| Homelab-style label change | Routine maintenance → direct main | Focused behavior and permission pass, then a local fast-forward and a replay on main. |
| Original greeting bug | Bug fix → PR | Presence check passes first, but exact output fails. The next commit needs its own replay. The PR record captures base and head. Merge and deploy remain unauthorized. |
| Staging greeting | Feature → deploy to test | A previous candidate's review leaves the gate pending. The current scorecard and review permit the simulated deploy. The fixture reads back revision and behavior. |

The script illustrates expected decisions and uses fixture review identities. Real delivery obtains authority and independent review from the project and owner.
