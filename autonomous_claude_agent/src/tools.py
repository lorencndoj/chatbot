# This file will contain the tools available to the autonomous agent.

def google_search(query: str) -> str:
    """
    Simulates a Google search.
    In a real implementation, this would use a Google Search API.
    For this project, it returns a mock result.
    """
    print(f"--- TOOL: Executing google_search with query: '{query}' ---")

    # Mock results based on expected queries
    if "example.com" in query:
        return """
[
  {
    "title": "Example Domain",
    "url": "http://example.com",
    "snippet": "Example Domain. This domain is for use in illustrative examples in documents. You may use this domain in literature without prior coordination or asking for permission."
  },
  {
    "title": "IANA-managed Reserved Domains",
    "url": "https://www.iana.org/domains/reserved",
    "snippet": "As described in RFC 2606 and RFC 6761, a number of domains are reserved for use in documentation and examples. These are: example.com, example.net, example.org."
  }
]
"""
    else:
        return f"No results found for query: {query}"
