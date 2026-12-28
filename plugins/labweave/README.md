# Labweave plugin

What labs charge to run an experiment or test a product, who runs it, and a way to ask them for quotes once you agree. It covers university core facilities, contract research organizations and testing labs in the United States and Europe.

It adds two things to Claude Code:

- **A skill** that reads [Labweave's](https://labweave.co) open price files, builds a budget from them, and checks a quote you already hold against what other labs print.
- **The Labweave connector** (`https://labweave.co/api/mcp`), eight read-only tools that find labs and compare their published prices.

## Install

```
/plugin marketplace add founden-bot/labweave-mcp
/plugin install labweave@labweave
```

You need no account and no key.

## Try it

- What does a label-free proteome cost per sample for a company in the United States?
- Budget RNA-seq for 24 mouse samples at an outside core, with every step that is billed apart.
- Which contract labs in Europe run patch clamp studies, and which of them print a price?
- I have a quote of $900 per sample for DIA proteomics. Is that high?
- Get me quotes to test three batches of my protein powder for heavy metals.

## What leaves your computer

Reading prices sends only the search terms. They are used to answer and are not kept.

A quote request is different. It sends your name, your email address and the description of your work to Labweave. The skill checks the request first without sending it, shows it to you, and sends it only after you say yes. Labweave asks you before it shares the request with a lab you did not name. Leave out patient data and anything confidential. The [privacy policy](https://labweave.co/legal/privacy) says what is kept.

Labweave is free for research teams. A lab that wins work from a request may pay Labweave a referral fee. No lab pays to be listed or to rank higher.

Questions: hello@labweave.co
