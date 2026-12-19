# OrbitPay Agent

Agent micropayments on Stellar with verifiable task receipts — built for Stellar Hacks: Full Orbit (2026).

## What it does
An AI agent pays a worker per completed task in XLM. Every payment carries a
SHA-256 memo hash of the task receipt (task, id, price), so anyone can verify
on Horizon that a specific payment settled a specific task — no trusted ledger,
no screenshots. This is the "agents got wallets" track of Stellar's 2026 mixtape,
in its smallest honest form.

## Who it is for
Agent builders who need to pay humans or other agents per task and later prove
what each payment was for (audits, disputes, accounting).

## How to run
```bash
python3 -m venv .venv && .venv/bin/pip install stellar-sdk
.venv/bin/python orbitpay.py
```
Testnet only, free via Friendbot. No env vars, no secrets, no mainnet funds.
The demo creates fresh agent+worker accounts, funds them, pays 3 tasks
(1.5 / 2.0 / 0.75 XLM), verifies each receipt hash against Horizon, and writes
`proof.json`.

## Proof it runs (Stellar testnet)
Agent `GBAVWLSB4IOIFPIPZM7YPLJTH7U6WRYSDLE5EFH7GJ4AG5SGAQSFOXNA`,
worker `GAXQ72HXM7UTL54YBK24UMNJOIN5VQJBJKOAURYJ6LY7RN2HV7NHZQEC`.

- t1 summarize-article 1.5 XLM — tx `f3502ec55b51d509e23155af8bfc4b4e0170b3ef30e8f4aa7100db51983b482e`
- t2 translate-id-en 2.0 XLM — tx `c69617837ed7e22ea24ad1c547617eba54cb4eb128b457db670d59a25b3a58f8`
- t3 label-image-batch 0.75 XLM — tx `7e995509559da95759643584247f263a01c7a2e6b44a7ccc7e59371d619d981a`

Verify: https://horizon-testnet.stellar.org/transactions/<tx> (memo_type=hash).
All three receipt hashes verified true in the run that produced `proof.json`.

## Honest status
Working: account creation, Friendbot funding, memo-hash payments, Horizon
verification. Not built: mainnet mode, stablecoin assets, x402 HTTP layer,
persistent agent identity. Those are next steps, not claimed here.
