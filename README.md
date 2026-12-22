# Kenneth Shank

I build and test AI workflows that show what they did and stop when the evidence is missing. Independent work at Petit Lapin Trading Ltd. · Calgary, Canada.

1. **[Work Receipts](https://github.com/LunaTIKTOK/work-receipts)** — A buyer reruns an agreed check. The demo accepts 35, rejects 36 with the same citation, and counts acceptance once. Run `python -B demo_buyer.py`.
2. **[CF-KYA Refund Sandbox](https://github.com/LunaTIKTOK/cf-kya-refund-sandbox)** — A mock provider records a refund and times out. The workflow finds the original refund without sending another. Run `python -B demo.py`.
3. **[Petit Lapin MCP](https://github.com/LunaTIKTOK/petit-lapin-mcp)** — Two local tools flag counterevidence and check declared scope. They advise; they don't authorize actions.

4. **[MCP Manifest Lock](https://github.com/LunaTIKTOK/petit-lapin-mcp/tree/manifest-lock-pilot/experiments/manifest-lock)** — Detects changes to reviewed MCP tool definitions and server identity. 16 local tests passed; proof-of-concept only.

5. **[Dynamic Key Broker](https://github.com/LunaTIKTOK/Cognitive-Firewall-Aperture/tree/dynamic-key-broker-pilot/experiments/dynamic-key-broker)** — Short-lived, one-use decrypt permits, revocation and AES-GCM key rotation. 39 passing local tests; synthetic prototype.

6. **[Sovereign Work Envelope](https://github.com/LunaTIKTOK/agent-exchange/tree/sovereign-work-envelope-pilot/experiments/sovereign-work-envelope)** — Verifiable agent provenance survives an encryption-suite change, with independent signing roles and rollback checks. 28 passing local tests; no production security claim.
7. **[Blind Work Transformation](https://github.com/LunaTIKTOK/agent-exchange/tree/blind-work-transform-pilot/experiments/blind-work-transform)** — Two separate proxy processes transform encrypted signed work; a third reconstructs the ciphertext from verifiable proofs. 15 passing PC tests using Rust/WASM n-PEP; synthetic research, not production security.
8. **[Durable Epoch Checkpoint](https://github.com/LunaTIKTOK/agent-exchange/tree/durable-epoch-checkpoint-pilot/experiments/durable-epoch-checkpoint)** — Owner-authorized quorum certificates and persistent vote/ancestry locks; 9 PC tests and 108 one-epoch assignments with no conflicts under the stated fault assumptions. Safety research, not full consensus.
9. **[Proof-Gated Epoch](https://github.com/LunaTIKTOK/agent-exchange/tree/proof-gated-epoch-pilot/experiments/proof-gated-epoch)** — Validators independently reconstruct ciphertext from real cryptographic proofs before voting; even a raw signed quorum on fabricated evidence is rejected. 32 combined PC tests; one-transition research.
10. **[Multi-Epoch Proof Chain](https://github.com/LunaTIKTOK/agent-exchange/tree/multi-epoch-chain-pilot/experiments/multi-epoch-chain)** — One encrypted signed artifact undergoes three successive blind key changes; each transition must pass real proof verification and owner-authorized quorum checks. 33 combined PC tests; synthetic trusted setup, not production security.
11. **[Verified Recipient Shares](https://github.com/LunaTIKTOK/agent-exchange/tree/verified-recipient-shares-pilot/experiments/verified-recipient-shares)** — Verifies the actual key-share scalar as well as the ciphertext transformation against the same individual factor commitments; source and recipient private deliveries remain separate. 29 new tests, 62 combined PC tests; synthetic trust model.
12. **[Verified Epoch Chain](https://github.com/LunaTIKTOK/agent-exchange/tree/verified-epoch-chain-pilot/experiments/verified-epoch-chain)** — Integrates actual individual-factor and key-share verification with three durable quorum-certified rekeys. A valid public history does not excuse a substituted recipient share. 63 combined PC tests; synthetic research.
13. **[Sealed Share Relay](https://github.com/LunaTIKTOK/agent-exchange/tree/sealed-share-relay-pilot/experiments/sealed-share-relay)** — Four custodians exchange encrypted shares and verified blind transformation proofs, while the coordinator receives no plaintext share or endpoint private key. 14 new tests, 77 combined PC tests; process separation is not hardened custody.
14. **[Sealed Provisioning](https://github.com/LunaTIKTOK/agent-exchange/tree/sealed-provisioning-pilot/experiments/sealed-provisioning)** — Six custody processes separate owner signing and initial key provisioning from the coordinating relay. All material travels in role-bound authenticated ciphertexts; 23 new tests, 100 combined PC tests. Synthetic process boundary only.
15. **[Certified Provisioning](https://github.com/LunaTIKTOK/agent-exchange/tree/certified-provisioning-pilot/experiments/certified-provisioning)** — Ten child processes; four independent validators reconstruct blind transformation evidence and commit local vote locks before three signatures gate honest recipient opening. 38/38 PC tests; not malicious-recipient or production security.
16. **[Certified Key Release](https://github.com/LunaTIKTOK/agent-exchange/tree/certified-key-release-pilot/experiments/certified-key-release)** — Both proxy processes withhold target key shares until independently verifying the exact certified transition; recipient derives only after both verified shares. 52/52 PC tests, including transport-versus-rejection checks. Conditional synthetic protocol, not production assurance.
17. **[Symbolic Key Lifecycle](https://github.com/LunaTIKTOK/agent-exchange/tree/symbolic-key-lifecycle-pilot/experiments/symbolic-key-lifecycle)** — Independent enumeration, BigInt dynamic programming and inclusion-exclusion cross-check generation-refresh policies over 128 epochs. 13/13 PC tests; symbolic mathematics, not a cryptographic recovery protocol.

[Official MCP SDK fork: host review integration](https://github.com/LunaTIKTOK/typescript-sdk/tree/petit-lapin-manifest-review/experiments/manifest-review-pilot) · Four passing local integration tests using the SDK's own in-memory transport; fork-only experiment, not merged upstream.

[Forecast evaluation](case-studies/lenny-paper-evaluation.md) · Why I didn't deploy the challenger, with a runnable synthetic scoring example.

[FieldOps Queue](https://github.com/LunaTIKTOK/fieldops-queue) · Three field-service decisions you can verify by hand.

These are testable prototypes, not production deployments or client results.
