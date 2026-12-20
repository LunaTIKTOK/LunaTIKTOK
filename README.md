# Kenneth Shank

**I build and test AI workflows that can show what they did and stop when the evidence is missing.**

I work on agent verification and evaluation at Petit Lapin Trading Ltd. I use AI coding tools to turn a failure case into a runnable prototype, then test what the system does when the model or provider is wrong.

## Start here

| Project | What you can see in minutes | What it does not prove |
| --- | --- | --- |
| [Work Receipts](https://github.com/LunaTIKTOK/work-receipts) | The buyer independently calculates 35, rejects 36 with the same source citation, and records a valid acceptance only once. Run `python -B demo_buyer.py`. | One pinned test on synthetic data, not upstream truth or payment authorization. |
| [CF-KYA Refund Sandbox](https://github.com/LunaTIKTOK/cf-kya-refund-sandbox) | A mock provider records a refund and times out. The workflow reconciles the original effect rather than sending a second refund. Run `python -B demo.py`. | Local simulation only. The gate and a conventional backend passed the same seven control cases; no demonstrated advantage yet. |
| [Petit Lapin MCP](https://github.com/LunaTIKTOK/petit-lapin-mcp) | Two installable tools surface counterevidence and check declared authority. The repository includes a stdio smoke test. | Advisory only. They can't grant permission or establish that evidence is true. |

## How I make decisions

[Why I kept a trading model out of deployment](case-studies/lenny-paper-evaluation.md). A challenger didn't beat market odds on fresh paper data. Separately, forcing more entries lost money despite a positive win rate. The decision was to keep the benchmark, not move the goalposts.

Interested in agent evaluation, AI operations, and applied AI implementation in Calgary or remotely within Canada.
