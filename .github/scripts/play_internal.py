"""Uploads an Android App Bundle to Google Play's internal testing track and rolls it out to the testers.

Usage: play_internal.py SERVICE_ACCOUNT_JSON PACKAGE AAB RELEASE_NAME

The service account needs release rights for the app in Play Console. A brand-new app takes its first bundle by
hand in Play Console; until then this script fails with Play's own message.
"""
import sys

from google.auth.transport.requests import AuthorizedSession
from google.oauth2 import service_account

API = "https://androidpublisher.googleapis.com/androidpublisher/v3/applications"
UPLOAD = "https://androidpublisher.googleapis.com/upload/androidpublisher/v3/applications"


def main(key_file, package, aab, name):
    creds = service_account.Credentials.from_service_account_file(
        key_file, scopes=["https://www.googleapis.com/auth/androidpublisher"])
    s = AuthorizedSession(creds)

    def ok(r, what):
        if r.status_code >= 300:
            print(f"::error::Google Play refused {what}: {r.status_code} {r.text[:600]}")
            sys.exit(1)
        return r.json()

    edit = ok(s.post(f"{API}/{package}/edits", json={}), "a new edit")["id"]
    with open(aab, "rb") as f:
        bundle = ok(s.post(f"{UPLOAD}/{package}/edits/{edit}/bundles", params={"uploadType": "media"}, data=f,
                           headers={"Content-Type": "application/octet-stream"}, timeout=600), "the bundle")
    code = bundle["versionCode"]
    ok(s.put(f"{API}/{package}/edits/{edit}/tracks/internal", json={"track": "internal", "releases": [
        {"name": name[:50], "versionCodes": [str(code)], "status": "completed"}]}), "the internal track")
    ok(s.post(f"{API}/{package}/edits/{edit}:commit"), "the commit")
    print(f"::notice::Google Play internal testing has versionCode {code} ({name})")


if __name__ == "__main__":
    main(*sys.argv[1:5])
