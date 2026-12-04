#!/bin/bash
# Verify all wikilinks in source papers resolve to actual files

echo "=== Verifying Wikilinks in Source Papers ==="
echo ""

broken_count=0
total_links=0

for source_file in wiki/sources/*.md; do
    echo "Checking $(basename $source_file)..."

    # Extract all wikilinks that start with capital letter (concepts/methods/findings, not sources)
    grep -oh "\[\[[A-Z][^]]*\]\]" "$source_file" 2>/dev/null | sort -u | while read link; do
        # Strip brackets to get name
        name=$(echo "$link" | sed 's/\[\[\(.*\)\]\]/\1/')

        total_links=$((total_links + 1))

        # Check if file exists in any node directory
        if [ ! -f "wiki/concepts/${name}.md" ] && \
           [ ! -f "wiki/methods/${name}.md" ] && \
           [ ! -f "wiki/findings/${name}.md" ]; then
            echo "  ❌ BROKEN: $link"
            broken_count=$((broken_count + 1))
        fi
    done
done

echo ""
if [ $broken_count -eq 0 ]; then
    echo "✅ All wikilinks verified — no broken links!"
else
    echo "⚠️  Found $broken_count broken wikilinks"
    echo ""
    echo "To fix: Create missing node files in wiki/concepts/, wiki/methods/, or wiki/findings/"
fi
