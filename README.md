# SinoCheck MCP

**China Company Intelligence for AI Agents**

Search and verify Chinese companies directly from Claude, Cursor, or any MCP-compatible AI assistant.

## What it does

- `search_company` — Find any registered Chinese company by name (Chinese or English)
- `get_company_detail` — Full profile: registered capital, shareholders, legal rep, business scope
- `get_company_risk` — Risk intel: court judgments, blacklist status, enforcement actions

## Use cases

- **KYB / Due diligence** — Verify Chinese suppliers and partners before signing contracts
- **Compliance** — Check for sanctions, court orders, and blacklist status
- **Investment research** — Validate Chinese counterparties and portfolio companies
- **Legal** — Background checks on Chinese entities for cross-border transactions

## Status

Currently in **private beta**. All queries are logged. To request access:

📧 Email: sinocheck.api@gmail.com  
Subject: `[Beta Access]` + your use case

We prioritize KYB, compliance, and due diligence teams.

## Quick start (Claude Desktop)

```json
{
  "mcpServers": {
    "sinocheck": {
      "command": "python3",
      "args": ["/path/to/server.py"]
    }
  }
}
```

## Data source

Powered by licensed Chinese business registry data. Returns English-translated, structured output optimized for LLM consumption.
