import aiohttp
from bs4 import BeautifulSoup
import re

async def scan_web_application(url: str) -> list:
    vulnerabilities = []
    async with aiohttp.ClientSession() as session:
        vulnerabilities += await check_xss(session, url)
        vulnerabilities += await check_sql_injection(session, url)
        vulnerabilities += await check_headers(session, url)
        vulnerabilities += await check_directory_traversal(session, url)
        vulnerabilities += await check_csrf(session, url)
    return vulnerabilities

async def check_xss(session, url):
    results = []
    async with session.get(url) as res:
        soup = BeautifulSoup(await res.text(), "html.parser")
        for form in soup.find_all("form"):
            results.append({
                "type": "XSS",
                "severity": "High",
                "title": "Potential XSS",
                "description": "Form may be vulnerable to XSS",
                "location": str(form),
                "recommendation": "Use input validation & encoding",
                "cvss_score": 7.5
            })
    return results

async def check_sql_injection(session, url):
    results = []
    if "=" in url:
        test_url = url.split("=")[0] + "='"
        async with session.get(test_url) as res:
            text = await res.text()
            if "sql" in text.lower():
                results.append({
                    "type": "SQL Injection",
                    "severity": "Critical",
                    "title": "SQL Injection Vulnerability",
                    "description": "SQL error detected",
                    "location": test_url,
                    "recommendation": "Use parameterized queries",
                    "cvss_score": 9.0
                })
    return results

async def check_headers(session, url):
    results = []
    async with session.get(url) as res:
        headers = res.headers
        required = ["X-Frame-Options", "Content-Security-Policy", "Strict-Transport-Security"]
        for h in required:
            if h not in headers:
                results.append({
                    "type": "Security Header",
                    "severity": "Medium",
                    "title": f"Missing {h}",
                    "description": "Missing security header",
                    "location": url,
                    "recommendation": f"Add {h} header",
                    "cvss_score": 5.0
                })
    return results

async def check_directory_traversal(session, url):
    # Placeholder for directory traversal check
    return []

async def check_csrf(session, url):
    # Placeholder for CSRF check
    return []
