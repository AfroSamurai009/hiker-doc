#!/bin/sh
# Opens the published docs and fails if they do not answer the way the
# hikerapi.com server is set up to serve them. Run it after a release of
# the docs.
#
# Usage:
#   sh scripts/check_published.sh https://hikerapi.com/docs/
#   sh scripts/check_published.sh http://localhost:480/docs/ https://hikerapi.com/docs/
#
# The first address is where to look. The second is the address the pages must
# name as canonical; it defaults to the first.
#
# Exit code: 0 the docs answer as they should, 1 something is broken,
# 2 nothing could be checked (Cloudflare challenged this machine).
set -eu

BASE="${1:?usage: check_published.sh <address of the docs, ending with a slash> [canonical address]}"
CANONICAL="${2:-$BASE}"

fail() {
    echo "FAIL $1" >&2
    exit 1
}

# Cloudflare asked this machine to prove it is a browser. That says nothing
# about the release, good or bad, so it is not a pass.
not_checked() {
    echo "NOT CHECKED: Cloudflare challenged the request for $1. Open it in a browser." >&2
    exit 2
}

# fetch <address> [curl options]: sets CODE (status code), BODY, FETCH_RC
# (curl's exit code: not 0 when the answer did not arrive in full) and
# MITIGATED (the cf-mitigated header: Cloudflare sets it to "challenge" when
# it challenges the caller; a curl older than 7.84 cannot read headers this
# way and leaves the placeholder there, which is not "challenge" either).
fetch() {
    address="$1"
    shift
    FETCH_RC=0
    out="$(curl --silent --show-error --max-time 20 "$@" \
        --write-out '\n%{http_code} %header{cf-mitigated}' "$address")" || FETCH_RC=$?
    last="$(printf '%s\n' "$out" | tail -n 1)"
    CODE="${last%% *}"
    MITIGATED="${last#* }"
    BODY="$(printf '%s\n' "$out" | sed '$d')"
    [ "$MITIGATED" != "challenge" ] || not_checked "$address"
}

# A page that must be there. It is asked again for half a minute before the
# check gives up, so a short network failure is not read as a broken release.
must_open() {
    fetch "$1" --fail --retry 5 --retry-delay 5 --retry-all-errors
    [ "$CODE" = "200" ] || fail "$1 answers $CODE"
    [ "$FETCH_RC" = "0" ] || fail "$1 did not arrive in full (curl exit $FETCH_RC)"
}

must_open "$BASE"
case "$BODY" in
    *"<link rel=\"canonical\" href=\"$CANONICAL\">"*) ;;
    *) fail "$BASE does not name $CANONICAL as its canonical address" ;;
esac
echo "OK   $BASE"

must_open "${BASE}getting-started/quick-start/"
echo "OK   ${BASE}getting-started/quick-start/"

must_open "${BASE}sitemap.xml"
case "$BODY" in
    *"<loc>$CANONICAL"*) ;;
    *) fail "sitemap.xml has no address under $CANONICAL" ;;
esac
echo "OK   ${BASE}sitemap.xml"

# A link without the trailing slash and with a query string, the way it is
# pasted into an email, must land on the docs with the query string kept.
bare="${BASE%/}?utm_source=check"
landed="$(curl --silent --show-error --max-time 20 --location --output /dev/null \
    --write-out '%{http_code} %{url_effective} %header{cf-mitigated}' "$bare")" \
    || fail "$bare did not arrive in full (curl exit $?)"
case "$landed" in
    *" challenge") not_checked "$bare" ;;
esac
landed="${landed% *}"
[ "$landed" = "200 ${BASE}?utm_source=check" ] || fail "$bare lands on: $landed"
echo "OK   $bare"

# A page that does not exist answers 404 with the docs' own page.
missing="${BASE}no-such-page/"
fetch "$missing"
[ "$CODE" = "404" ] || fail "$missing answers $CODE, expected 404"
[ "$FETCH_RC" = "0" ] || fail "$missing did not arrive in full (curl exit $FETCH_RC)"
case "$BODY" in
    *"This page does not exist"*) ;;
    *) fail "$missing is not the docs' 404 page" ;;
esac
echo "OK   $missing is a 404"
