#!/usr/bin/env python3
"""AIShield CLI — MCP Server Security Scanner

Usage:
    python cli.py <github_url>
    python cli.py https://github.com/owner/repo
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aishield_scan import scan
from rules_v3 import get_rule_count

def main():
    if len(sys.argv) < 2:
        print("Usage: python cli.py <github_url>")
        print("Examples:")
        print("  python cli.py https://github.com/modelcontextprotocol/servers")
        sys.exit(1)
    
    target = sys.argv[1]
    print(f"\n🛡️  AIShield Security Scanner")
    print(f"   Target: {target}")
    print(f"   Rules: {get_rule_count()}\n")
    
    try:
        result = scan("github", target, name="", description="")
    except Exception as e:
        print(f"❌ Scan failed: {e}")
        sys.exit(1)
    
    if not result:
        print("❌ No result returned")
        sys.exit(1)
    
    overall = result.get("overall_score", 0)
    risk = result.get("risk_level", "unknown")
    badge = result.get("badge_level", "none")
    findings = result.get("findings", [])
    if not isinstance(findings, list):
        findings = []
    
    print(f"   Overall Score: {overall}/100")
    print(f"   Risk Level: {risk}")
    print(f"   Badge: {badge}")
    print(f"   Issues Found: {len(findings)}")
    print(f"\n{'='*50}")
    
    if findings:
        print(f"\n⚠️  Security Issues:")
        for i, item in enumerate(findings[:20], 1):
            if not isinstance(item, dict):
                continue
            severity = item.get("severity", "INFO").upper()
            icon = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🔵"}.get(severity, "⚪")
            desc = item.get("description", "unknown")
            f = item.get("file", "")
            cat = item.get("type", "")
            print(f"  {i}. {icon} [{severity}] {cat}: {desc}")
            if f:
                print(f"     📁 {f}")
    
    print(f"\n✅ Scan complete.")
    print(f"   Badge: {badge} | Score: {overall}/100 | Risk: {risk}")
    print(f"   Get remediation at https://aishield.tools")

if __name__ == "__main__":
    main()
