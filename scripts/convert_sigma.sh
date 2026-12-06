#!/bin/sh
# Check the Sigma rules and filters, then convert them to SIEM queries.
#
#   SIGMA=/path/to/sigma SIGMA_KUSTO=/path/to/sigma scripts/convert_sigma.sh
#
# sigma-cli is not a dependency of this repo. detections/README.md lists the
# versions used and why there are two. Output goes to detections/converted/ and
# is committed, so a reviewer can read the queries without installing anything.
# The sample organization's sanctioned-services filters are applied, so the
# queries show the NOT clause a real deployment would have.
set -eu
cd "$(dirname "$0")/.."
: "${SIGMA:?set SIGMA to sigma-cli 4.x with the splunk and elasticsearch backends}"
: "${SIGMA_KUSTO:?set SIGMA_KUSTO to sigma-cli 3.x with the kusto backend}"

RULES=detections/rules
FILTERS=detections/filters
OUT=detections/converted
BASE="$RULES/shadow_ai_large_upload.yml"   # the rule the correlation counts
SINGLE=$(grep -L '^correlation:' "$RULES"/*.yml | sort)
CORRELATION=$(grep -l '^correlation:' "$RULES"/*.yml | sort)
FILTER_ARGS=""
for f in "$FILTERS"/*.yml; do FILTER_ARGS="$FILTER_ARGS --filter $f"; done

# The ATT&CK tag validator downloads ATT&CK data at run time. The rules carry
# no ATT&CK tags (docs/framework-mapping.md says why), so skip it.
"$SIGMA" check --fail-on-issues -x attacktag "$RULES" "$FILTERS"

convert() {  # TARGET OUTFILE BINARY PIPELINE_ARGS
    target=$1 out=$2 bin=$3 pipeline=$4
    : > "$out"
    for rule in $SINGLE; do
        echo "### $rule" >> "$out"
        # shellcheck disable=SC2086
        "$bin" convert -t "$target" $pipeline $FILTER_ARGS "$rule" >> "$out"
        echo >> "$out"
    done
}

convert splunk "$OUT/splunk.txt" "$SIGMA" "--without-pipeline"
convert esql "$OUT/elastic-esql.txt" "$SIGMA" "--without-pipeline"
convert kusto "$OUT/sentinel-asim-kql.txt" "$SIGMA_KUSTO" "-p sentinel_asim -p detections/pipelines/sentinel_asim_additions.yml"

# Correlation rules: the Splunk and ES|QL backends support them. The output
# repeats the base rule's query first, then the correlation query.
for rule in $CORRELATION; do
    for pair in "splunk splunk.txt" "esql elastic-esql.txt"; do
        set -- $pair
        echo "### $rule (correlation; first query is the base rule)" >> "$OUT/$2"
        # shellcheck disable=SC2086
        "$SIGMA" convert -t "$1" --without-pipeline $FILTER_ARGS "$rule" "$BASE" >> "$OUT/$2"
        echo >> "$OUT/$2"
    done
done
echo "checked and converted $(ls "$RULES"/*.yml | wc -l) rules with $(ls "$FILTERS"/*.yml | wc -l) filters into $OUT"
