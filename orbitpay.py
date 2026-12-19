#!/usr/bin/env python3
"""OrbitPay Agent - agent micropayments on Stellar testnet with verifiable receipts.
An AI agent pays a worker per completed task in XLM; each payment carries a
SHA-256 memo hash of the task receipt, so anyone can verify amount+task on Horizon.
Free testnet only. No mainnet funds."""
import base64, hashlib, json, sys, urllib.request
from stellar_sdk import Keypair, Network, Server, TransactionBuilder, Asset

HORIZON = "https://horizon-testnet.stellar.org"
server = Server(HORIZON)

def friendbot(pub):
    urllib.request.urlopen(urllib.request.Request(f"https://friendbot.stellar.org/?addr={pub}", headers={"User-Agent":"Mozilla/5.0"}), timeout=60).read()

def receipt_hash(task):
    return hashlib.sha256(json.dumps(task, sort_keys=True).encode()).hexdigest()

def pay(sender: Keypair, dest: str, amount: str, task: dict) -> str:
    acct = server.load_account(sender.public_key)
    tx = (TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
          .append_payment_op(dest, Asset.native(), amount)
          .add_hash_memo(bytes.fromhex(receipt_hash(task)))
          .set_timeout(60).build())
    tx.sign(sender)
    return server.submit_transaction(tx)["hash"]

def verify(tx_hash: str, task: dict) -> bool:
    tx = server.transactions().transaction(tx_hash).call()
    return tx.get("memo_type") == "hash" and base64.b64decode(tx.get("memo","")).hex() == receipt_hash(task)

def main():
    agent, worker = Keypair.random(), Keypair.random()
    print("agent ", agent.public_key); print("worker", worker.public_key)
    friendbot(agent.public_key); friendbot(worker.public_key)
    tasks = [
        {"task": "summarize-article", "id": "t1", "price_xlm": "1.5"},
        {"task": "translate-id-en", "id": "t2", "price_xlm": "2.0"},
        {"task": "label-image-batch", "id": "t3", "price_xlm": "0.75"},
    ]
    out = {"agent": agent.public_key, "worker": worker.public_key, "payments": []}
    for t in tasks:
        h = pay(agent, worker.public_key, t["price_xlm"], t)
        ok = verify(h, t)
        print(t["id"], t["price_xlm"], "XLM tx", h, "receipt-verified", ok)
        out["payments"].append({**t, "tx": h, "verified": ok})
    bal = server.accounts().account_id(worker.public_key).call()["balances"]
    print("worker balances", bal)
    json.dump(out, open("proof.json", "w"), indent=2)
    print("wrote proof.json")

if __name__ == "__main__":
    main()
