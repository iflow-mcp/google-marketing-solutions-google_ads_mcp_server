# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""
A Google Ads MCP server.
"""

import os
from pathlib import Path
from typing import Iterable, List, MutableSequence

from fastmcp import FastMCP
from fastmcp.resources import FileResource
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.v20.services.services.customer_service.client import (
    CustomerServiceClient,
)
from google.ads.googleads.v20.services.services.google_ads_service import (
    GoogleAdsServiceClient,
)
from google.ads.googleads.v20.services.types.customer_service import (
    ListAccessibleCustomersResponse,
)
from google.ads.googleads.v20.services.types.google_ads_service import (
    GoogleAdsRow,
    SearchGoogleAdsStreamResponse,
)
from pydantic import AnyUrl

mcp = FastMCP("Google Ads")


class GoogleAdsClientManager:
    """Manages the Google Ads client."""

    def __init__(self, config_path: str = "./google-ads.yaml"):
        self.config_path = config_path
        self.client: GoogleAdsClient | None = None

    def get_client(self) -> GoogleAdsClient:
        """Initializes and returns the Google Ads client, cached for reuse."""
        if self.client is None:
            os.environ["GOOGLE_ADS_CONFIGURATION_FILE_PATH"] = self.config_path
            self.client = GoogleAdsClient.load_from_storage()
        return self.client


client_manager = GoogleAdsClientManager()


RESOURCES = {
    "gaql-query-grammar": {
        "path": "docs/google_ads_api_query_grammar.md",
        "description": "A summary of the GAQL grammar.",
    },
    "gaql-query-structure": {
        "path": "docs/google_ads_api_query_structure.md",
        "description": "A summary of the GAQL query structure.",
    },
    "gaql-date-ranges": {
        "path": "docs/google_ads_api_date_ranges.md",
        "description": "How to use date ranges in GAQL queries.",
    },
    "gaql-case-sensitivity": {
        "path": "docs/google_ads_api_case_sensitivity.md",
        "description": "How case sensitivity affects GAQL queries.",
    },
    "gaql-ordering-and-limiting-results": {
        "path": "docs/google_ads_api_ordering_and_limiting.md",
        "description": "How to use ordering and limiting in GAQL queries.",
    },
    "gaql-query-cookbook": {
        "path": "docs/google_ads_api_cookbook.md",
        "description": "A cookbook of GAQL queries.",
    },
}

for name, resource in RESOURCES.items():
    path = Path(resource["path"]).resolve()
    if path.exists():
        mcp.add_resource(
            FileResource(
                uri=AnyUrl(f"resource://{name}"),
                path=path,
                name=name,
                description=resource["description"],
                mime_type="text/markdown",
                tags={"documentation"},
            )
        )


@mcp.tool
def list_accounts():
    client = client_manager.get_client()
    customer_service: CustomerServiceClient = client.get_service(
        "CustomerService"
    )
    accessible_customers: ListAccessibleCustomersResponse = (
        customer_service.list_accessible_customers()
    )
    return type(accessible_customers).to_json(accessible_customers)


@mcp.tool
def search_stream(
    customer_id: str,
    query: str,
    login_customer_id: str | None = None,
):
    client = client_manager.get_client()
    if login_customer_id:
        client.login_customer_id = login_customer_id
    service: GoogleAdsServiceClient = client.get_service("GoogleAdsService")
    stream: Iterable[SearchGoogleAdsStreamResponse] = service.search_stream(
        customer_id=customer_id,
        query=query,
    )
    results: List[str] = []
    for batch in stream:
        rows: MutableSequence[GoogleAdsRow] = batch.results
        for row in rows:
            results.append(type(row).to_json(row))
    return results


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
