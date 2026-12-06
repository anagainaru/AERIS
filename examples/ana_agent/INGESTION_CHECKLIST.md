# Paper Ingestion Checklist

**Use this checklist after every paper to ensure complete knowledge graph integration.**

---

## Phase 1: Source Document Creation

- [ ] Extract PDF text: `python env/bin/python scripts/extract_pdf_text.py papers/raw/<paper>.pdf`
- [ ] Create source note: `wiki/sources/<paper_name>.md`
- [ ] Include required sections:
  - [ ] Citation/metadata
  - [ ] Abstract & core problem
  - [ ] Methods summary
  - [ ] Main findings
  - [ ] Key concepts (with wikilinks)
  - [ ] Connections to other papers
  - [ ] Technical details

---

## Phase 1.5: Verify Source Claims (NEW - CRITICAL)

**CATCH HALLUCINATIONS BEFORE THEY SPREAD**

```bash
python3 scripts/verify_source_claims.py wiki/sources/<paper_name>.md papers/raw/<paper_name>.txt
```

- [ ] Run verification script
- [ ] Review report for unsupported claims
- [ ] **If unsupported claims found:**
  - [ ] Check PDF text manually
  - [ ] Remove hallucinated content OR
  - [ ] Add "[inference]" tag if reasonable extrapolation OR
  - [ ] Mark with "(?)" if uncertain
- [ ] Re-run until report shows 0 unsupported claims

**Must pass before continuing to node extraction!**

---

## Phase 2: Node Extraction (CRITICAL)

**DO NOT SKIP — This creates the actual graph nodes!**

### Step 2a: Extract all wikilinks

```bash
grep -oh "\[\[[A-Z][^]]*\]\]" wiki/sources/<paper_name>.md | sort -u
```

### Step 2b: Create concept nodes

For EACH `[[ConceptName]]` found:

- [ ] Check if exists: `ls wiki/concepts/<ConceptName>.md`
- [ ] If missing, create using concept template (see CLAUDE.md Track 2)
- [ ] Include: Definition, key properties, papers using it, related concepts

### Step 2c: Create method nodes

For EACH `[[MethodName]]` found:

- [ ] Check if exists: `ls wiki/methods/<MethodName>.md`
- [ ] If missing, create using method template (see CLAUDE.md Track 2)
- [ ] Include: Description, procedure steps, applications, related methods

### Step 2d: Create finding nodes

For EACH `[[FindingX]]` found:

- [ ] Check if exists: `ls wiki/findings/<FindingX>.md`
- [ ] If missing, create using finding template (see CLAUDE.md Track 2)
- [ ] Include: Finding statement, evidence, implications, cross-paper connections

### Step 2e: Verify no broken links

```bash
./scripts/verify_wikilinks.sh
```

**Must show:** ✅ All wikilinks verified — no broken links!

---

## Phase 3: Citation Mapping

- [ ] Create `papers/citemaps/<paper_name>.tsv`
- [ ] Format: `cite_num\tlocation\tdescription`
- [ ] Map all `[n]` references in source note to paper locations

---

## Phase 4: Index Updates

### Update wiki/index.md:

- [ ] Add paper to "Ingested Papers" list (with 🎯 for key papers)
- [ ] Update statistics:
  - [ ] Total papers count
  - [ ] Total concepts count: `ls wiki/concepts/*.md | wc -l`
  - [ ] Total methods count: `ls wiki/methods/*.md | wc -l`
  - [ ] Total findings count: `ls wiki/findings/*.md | wc -l`
- [ ] Add cross-paper discoveries if any

### Update wiki/hot.md:

- [ ] Add ingestion summary at TOP (newest first)
- [ ] Include: Paper name, key concepts extracted, notable connections

### Update wiki/log.md:

- [ ] Append entry at TOP (newest first)
- [ ] Include: Date, paper name, nodes created, issues resolved

---

## Phase 5: Final Verification

```bash
# Count nodes by type
echo "Sources: $(ls wiki/sources/*.md | wc -l)"
echo "Concepts: $(ls wiki/concepts/*.md | wc -l)"
echo "Methods: $(ls wiki/methods/*.md | wc -l)"
echo "Findings: $(ls wiki/findings/*.md | wc -l)"

# Verify no broken links
./scripts/verify_wikilinks.sh
```

**Success criteria:**
- ✅ All wikilinks resolve
- ✅ All statistics match actual file counts
- ✅ Obsidian graph shows new nodes in correct colors

---

## Obsidian Verification

Open Obsidian vault and verify:

- [ ] New source node appears (blue)
- [ ] New concept nodes appear (purple)
- [ ] New method nodes appear (green)
- [ ] New finding nodes appear (orange)
- [ ] Links connect to existing nodes
- [ ] No broken link warnings

---

## Common Issues

**Issue:** Wikilinks created but files don't exist  
**Fix:** Create the actual `.md` files using templates from CLAUDE.md

**Issue:** Template placeholders left in nodes  
**Fix:** Fill in all sections — no `[TODO]` or `[Example]` text

**Issue:** Statistics don't match file counts  
**Fix:** Run counts again and update `wiki/index.md`

**Issue:** Obsidian shows wrong colors  
**Fix:** Check file is in correct directory (concepts/, methods/, findings/)

---

## Quick Reference: Node Count Commands

```bash
# Source papers
ls wiki/sources/*.md | wc -l

# Concept nodes
ls wiki/concepts/*.md | wc -l

# Method nodes
ls wiki/methods/*.md | wc -l

# Finding nodes
ls wiki/findings/*.md | wc -l

# Total wiki pages
find wiki -name "*.md" | wc -l
```

---

**Remember:** The goal is a complete, interconnected knowledge graph with zero broken links!
