# -*- coding: utf-8 -*-
"""每天對 Supabase 發一次查詢，避免免費專案閒置被自動暫停。

需要環境變數 SUPABASE_URL 與 SUPABASE_SERVICE_KEY（由 GitHub Actions Secrets 提供）。
"""
import os
import sys
import urllib.error
import urllib.request


def main():
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_SERVICE_KEY", "")
    if not url or not key:
        print("缺少 SUPABASE_URL 或 SUPABASE_SERVICE_KEY", file=sys.stderr)
        return 1

    req = urllib.request.Request(
        f"{url}/rest/v1/feeapp_expense_items?select=id&limit=1",
        headers={"apikey": key, "Authorization": f"Bearer {key}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"Supabase ping ok: HTTP {resp.status}")
            return 0
    except urllib.error.HTTPError as e:
        print(f"Supabase ping failed: HTTP {e.code}", file=sys.stderr)
    except urllib.error.URLError as e:
        print(f"Supabase ping failed: {e.reason}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
