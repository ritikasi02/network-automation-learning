# Module 4: Controller APIs

**Project:** Catalyst Center Automation Toolkit (+ Meraki integration)
**Duration:** 4–5 weeks
**AUTOCOR mapping:** Domain **1.6** (REST APIs: token auth, pagination, rate limits, error handling, persistent auth); Domain **1.4** (Python automation of VLANs/interfaces/inventory); Domain **3.3** (diagnose from output); Domain **3.6** (secrets, least privilege)

---

## Philosophy — read this first

Module 3 taught you to talk HTTP to **one box at a time** (CML). Module 4 is the leap
the whole industry made: instead of scripting each device, you talk to a **controller** —
one brain that already manages hundreds or thousands of devices — and ask *it* to do the work.

- **Module 2 (SSH):** you are a robot typing CLI into each switch. One connection per box.
- **Module 3 (REST to CML):** you talk HTTP to one lab system.
- **Module 4 (controllers):** you talk HTTP to **one API** that fans out to the whole fabric.

The interview value is not "I called an API." It is: *"I understand the controller model —
northbound vs southbound, why a single source of truth beats per-device scripting — and I can
authenticate, page through large inventories, handle rate limits, and wrap two different
vendor APIs (on-prem Catalyst Center and cloud-hosted Meraki) behind one reusable client."*

---

## The two controllers we use

| | **Catalyst Center** (formerly DNA Center) | **Meraki Dashboard** |
|---|---|---|
| Where it runs | On-prem appliance you own | Cisco's cloud (SaaS) |
| Auth style | POST Basic creds → short-lived **token** (`X-Auth-Token`) | Long-lived **API key** header (`X-Cisco-Meraki-API-Key` / Bearer) |
| Mental model | Your private network brain in your data center | A network brain Cisco runs for you |
| Interview angle | token lifecycle, RBAC, Intent API | org → network → device hierarchy, rate limits |

Learning both teaches the same *job* (get inventory, push config) through two different
*auth and hierarchy* models — exactly what multi-vendor automation feels like in the field.

---

## What you will build

A Python toolkit that:

1. **Authenticates** to Catalyst Center (token) and Meraki (API key) — secrets from env, never hardcoded
2. **Pulls inventory** — devices, sites, health, reachability
3. **Handles scale** — pagination (large device lists) and 429 rate-limit backoff (AUTOCOR 1.6)
4. **Wraps each API in a reusable client class** — same pattern you built for CML in Module 3
5. **Combines both platforms** behind one small CLI tool
6. **Fails the way production must** — 401 token-expired refresh, timeouts, specific HTTP errors

You write the code. This README + `theory_guide.md` teach the concepts; sessions build step by step.

---

## Session plan

Each session follows: **explain → build → break & fix → recall**.

| Session | Goal |
|---|---|
| **S1** | Controller mental model (northbound/southbound, source of truth); pick the live target (DevNet sandbox vs your real controller) |
| **S2** | Catalyst Center token auth: POST Basic creds → `X-Auth-Token`; call one protected endpoint |
| **S3** | Pull device inventory; walk the JSON; write a small report |
| **S4** | Build the reusable `CatalystClient` class (login, get_devices, token refresh on 401) |
| **S5** | Pagination + 429 rate-limit backoff against a large inventory |
| **S6** | Site health / reachability; diagnose a failing device from the output (3.3) |
| **S7** | Meraki API key auth: org → network → device hierarchy |
| **S8** | Build `MerakiClient`; pull cloud-managed inventory |
| **S9+** | Combine both behind one CLI; polish; README; push to GitHub |

Session 1 needs **no credentials** — it is pure mental model + choosing our target.

---

## Lab options (from Session 2 onward)

| Option | When to use |
|---|---|
| **Cisco DevNet always-on Catalyst Center sandbox** | Default for learning — public, safe, nothing to break |
| **Cisco DevNet always-on Meraki sandbox** | Default for the Meraki half |
| **Your real controllers** | Later, read-only, once the pattern is solid |

We pick the live target together in Session 1. Never put controller passwords or API keys in `.py` files.

---

## How to set up (Session 1)

```bash
# from repo root — reuse the same venv as earlier modules
source .venv/bin/activate
pip install -r module4_controller_apis/requirements.txt   # (we create this in S1)

cd module4_controller_apis
```

You will create the first script yourself. Do not copy a finished client.

---

## Security ground rules

- **Never** hardcode usernames, passwords, tokens, or API keys in `.py` files
- Read secrets from environment variables or a gitignored `.env` (commit only `.env.example`)
- Treat the Catalyst token and Meraki key like passwords — they grant real access
- Prefer read-only calls while learning; least privilege always (AUTOCOR 3.6)
