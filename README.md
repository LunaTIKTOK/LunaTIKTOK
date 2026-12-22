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
18. **[Generation Authorization](https://github.com/LunaTIKTOK/agent-exchange/tree/generation-authorization-pilot/experiments/generation-authorization)** — Two new public registrations and actual proof-of-possession signatures bind each authenticated generation to its prior quorum checkpoint. 15/15 PC tests including 32 generations; enrollment control plane, not secret recovery.
19. **[Generation-bound Release](https://github.com/LunaTIKTOK/agent-exchange/tree/generation-bound-release-pilot/experiments/generation-bound-release)** — Five stable generation custodians govern two full certified encrypted work episodes, each with ten independent work custodians and actual share gating. 20/20 PC tests; trusted local synthetic fixture.

20. **[Portable Work Audit](https://github.com/LunaTIKTOK/agent-exchange/tree/portable-work-audit-pilot/experiments/portable-work-audit)** — Independently replay signed authorization and actual proof chains without decryption; 13/13 targeted tests and final 20/20 live regression (one intermittent prior transport failure documented).
21. **[Exact Evidence Log](https://github.com/LunaTIKTOK/agent-exchange/tree/exact-evidence-log-pilot/experiments/exact-evidence-log)** — Commit exact evidence and anchor bytes, verify inclusion and append-only history against independently pinned heads; 12/12 tests, including 4,224 exhaustive mathematical cases.

22. **[Durable Witnessed Exact Evidence](https://github.com/LunaTIKTOK/agent-exchange/tree/durable-witnessed-exact-evidence-pilot/experiments/durable-witnessed-exact-evidence)** — Four durable witness stores independently replay exact evidence and append proofs; three votes certify a head, with conflict refusal across reopen. 3/3 reviewed integration tests; synthetic parent-held keys.

23. **[Local Signing Custody](https://github.com/LunaTIKTOK/agent-exchange/tree/local-signing-custody-pilot/experiments/local-signing-custody)** — Five local processes retain distinct ephemeral signing keys; actual evidence replay, durable vote-lock reopen, certified append and fail-closed transport. 3/3 reviewed integration tests; no crash key recovery or remote independence.

24. **[Authenticated Roster Transition](https://github.com/LunaTIKTOK/agent-exchange/tree/roster-transition-pilot/experiments/roster-transition)** — Old and new 3-of-4 thresholds rotate independently enrolled witness keys; append and rotation share durable vote locks. 14/14 reviewed PC tests. Standalone synthetic model, not private-key recovery.

25. **[Rotating Evidence Log](https://github.com/LunaTIKTOK/agent-exchange/tree/rotating-evidence-log-pilot/experiments/rotating-evidence-log)** — Actual encrypted-work audit histories survive a dual-quorum witness handoff; every signer replays exact evidence before shared durable voting. 4/4 independently reviewed integration tests. Same-host research only.

26. **[Confidential Treasury Settlement](https://github.com/LunaTIKTOK/agent-exchange/tree/confidential-treasury-settlement-pilot/experiments/confidential-treasury-settlement)** — Signed spending mandates, independently accepted encrypted-work evidence, durable budget conservation and uncertain-payment reconciliation. 12/12 reviewed PC tests; synthetic ledger only.

27. **[Agent Work MCP](https://github.com/LunaTIKTOK/agent-exchange/tree/agent-work-mcp-pilot/experiments/agent-work-mcp)** — A runnable buyer-side MCP tool using the official SDK to verify encrypted-work evidence against an independently supplied anchor. Real local client/server integration passed twice, including a clean locked dependency install; no authority or payment authorization.

    [Verified installation package](https://github.com/LunaTIKTOK/agent-exchange/blob/agent-work-package-pilot/experiments/PACKAGING_VALIDATION.md) · Exact 14-file release archive, pinned dependencies and clean installed client test; registry registration pending.

28. **[INAM Delivery Interoperability](https://github.com/LunaTIKTOK/agent-exchange/tree/inam-delivery-interop-pilot/experiments/inam-delivery-interop)** — Independently reproduces three published INAM signed-delivery vectors; separates byte evidence from explicit local acceptance criteria. 15/15 reviewed offline tests, no dependencies or payments.

**[Seven-hour research map](https://github.com/LunaTIKTOK/agent-exchange/blob/local-signing-custody-pilot/experiments/RESEARCH_MAP.md)** — Sixteen verified research milestones, end-to-end architecture, mathematical assumptions, reproducibility guide, limitations and next experiments.

[Official MCP SDK fork: host review integration](https://github.com/LunaTIKTOK/typescript-sdk/tree/petit-lapin-manifest-review/experiments/manifest-review-pilot) · Four passing local integration tests using the SDK's own in-memory transport; fork-only experiment, not merged upstream.

[Forecast evaluation](case-studies/lenny-paper-evaluation.md) · Why I didn't deploy the challenger, with a runnable synthetic scoring example.

[FieldOps Queue](https://github.com/LunaTIKTOK/fieldops-queue) · Three field-service decisions you can verify by hand.

These are testable prototypes, not production deployments or client results.
