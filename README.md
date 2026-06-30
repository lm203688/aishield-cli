# AIShield CLI

> MCP Server Security Scanner — 119 rules aligned with OWASP MCP Top 10

## Quick Start

```bash
# Scan a GitHub repo
python cli.py https://github.com/modelcontextprotocol/servers

# Scan an MCP endpoint
python cli.py https://example.com/mcp
```

## What It Does

AIShield CLI scans MCP (Model Context Protocol) servers for security vulnerabilities:

- **119 detection rules** aligned with OWASP MCP Top 10
- **Tool Poisoning detection** — malicious code in MCP tools
- **Rug Pull detection** — behavior changes between versions
- **Taint Analysis** — untrusted data flow tracking
- **Trust Boundary violations** — cross-boundary data leaks
- **Typosquatting detection** — fake package names

## Rule Categories

| Category | Rules | Description |
|----------|-------|-------------|
| Tool Poisoning | 24 | Detects malicious code injection in MCP tools |
| Rug Pull | 18 | Detects behavior changes between versions |
| Taint Analysis | 22 | Tracks untrusted data flow |
| Trust Boundary | 15 | Detects cross-boundary data leaks |
| Typosquatting | 12 | Detects fake package names |
| OWASP MCP Top 10 | 28 | OWASP-aligned security checks |

## Usage

### Scan a GitHub Repository

```bash
python cli.py https://github.com/owner/mcp-server-repo
```

### Scan an MCP Endpoint

```bash
python cli.py https://mcp-server.example.com
```

## Integration

### Use as Python module

```python
from aishield_scan import scan_github_repo

result = scan_github_repo("https://github.com/owner/repo")
print(f"Risk score: {result['risk_score']}/100")
print(f"Issues: {result['total_issues']}")
```

### CI/CD Integration

```yaml
# .github/workflows/security.yml
name: MCP Security Scan
on: [push, pull_request]
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: AIShield Scan
        run: |
          git clone https://github.com/lm203688/aishield-cli.git
          python aishield-cli/cli.py ${{ github.server_url }}/${{ github.repository }}
```

## Requirements

- Python 3.8+
- No external dependencies (uses standard library only)

## Pricing

- **CLI scan**: Free (local scanning)
- **Detailed remediation report**: $5/scan at aishield.tools
- **Continuous monitoring**: $19/month (daily scans + alerts)
- **Enterprise**: Custom pricing

## Related

- [AIShield Platform](https://aishield.tools) — Full security audit + remediation
- [awesome-mcp-security](https://github.com/lm203688/awesome-mcp-security) — Curated MCP security resources

## License

MIT
