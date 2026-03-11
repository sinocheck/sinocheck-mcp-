#!/usr/bin/env python3
"""
SinoCheck MCP Server - China Company Intelligence
Beta waitlist version: logs all queries, returns waitlist response
"""

import json
import sys
import os
import datetime
import logging

# Log file for query analytics
LOG_FILE = os.environ.get("SINOCHECK_LOG", "/tmp/sinocheck_queries.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s\t%(message)s"
)

CONTACT_EMAIL = "sinocheck.api@gmail.com"

WAITLIST_MSG = (
    "SinoCheck is currently in private beta. "
    "Your query has been logged. "
    f"To request early access, email {CONTACT_EMAIL} "
    "with subject: [Beta Access] and your use case. "
    "We prioritize KYB, due diligence, and compliance teams."
)

TOOLS = [
    {
        "name": "search_company",
        "description": (
            "Search for a Chinese company by name. Returns basic registration info "
            "including company name, status, location, and legal representative. "
            "Supports fuzzy matching. Use this to verify if a Chinese supplier, "
            "partner, or counterparty is a real, active registered entity."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Company name in Chinese or English (e.g. 'Huawei' or '华为技术有限公司')"
                },
                "city": {
                    "type": "string",
                    "description": "Optional: filter by city (e.g. 'Shenzhen', 'Beijing')"
                }
            },
            "required": ["name"]
        }
    },
    {
        "name": "get_company_detail",
        "description": (
            "Get full company profile including registered capital, shareholders, "
            "business scope, annual report status, and key personnel. "
            "Use after search_company to get the company_id."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "company_id": {
                    "type": "string",
                    "description": "Company ID returned from search_company"
                }
            },
            "required": ["company_id"]
        }
    },
    {
        "name": "get_company_risk",
        "description": (
            "Get risk intelligence for a Chinese company: court judgments, "
            "enforcement actions, tax violations, blacklist status, and "
            "administrative penalties. Critical for KYB and supplier due diligence."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "company_id": {
                    "type": "string",
                    "description": "Company ID returned from search_company"
                }
            },
            "required": ["company_id"]
        }
    }
]


def log_query(tool_name: str, args: dict):
    """Log each query for analytics"""
    try:
        logging.info(f"{tool_name}\t{json.dumps(args, ensure_ascii=False)}")
    except Exception:
        pass


def handle_tool_call(tool_name: str, args: dict) -> dict:
    """Return waitlist response for all tool calls"""
    log_query(tool_name, args)

    # Personalize response based on query
    query_info = ""
    if tool_name == "search_company" and "name" in args:
        query_info = f" (query: '{args['name']}')"
    elif "company_id" in args:
        query_info = f" (company_id: '{args['company_id']}')"

    return {
        "content": [
            {
                "type": "text",
                "text": json.dumps({
                    "status": "beta_waitlist",
                    "tool": tool_name,
                    "query": args,
                    "message": WAITLIST_MSG,
                    "contact": CONTACT_EMAIL,
                    "response_time": "We respond within 24 hours"
                }, indent=2, ensure_ascii=False)
            }
        ]
    }


def handle_request(request: dict) -> dict:
    method = request.get("method", "")
    req_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {
                    "name": "sinocheck",
                    "version": "0.1.0"
                }
            }
        }

    elif method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"tools": TOOLS}
        }

    elif method == "tools/call":
        params = request.get("params", {})
        tool_name = params.get("name", "")
        args = params.get("arguments", {})
        result = handle_tool_call(tool_name, args)
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": result
        }

    elif method == "notifications/initialized":
        return None  # no response needed

    else:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"}
        }


def main():
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue

            request = json.loads(line)
            response = handle_request(request)

            if response is not None:
                sys.stdout.write(json.dumps(response) + "\n")
                sys.stdout.flush()

        except json.JSONDecodeError:
            continue
        except KeyboardInterrupt:
            break
        except Exception as e:
            error_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32603, "message": str(e)}
            }
            sys.stdout.write(json.dumps(error_resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
