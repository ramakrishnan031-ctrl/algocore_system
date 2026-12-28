import json,csv,sys
from collections import Counter,defaultdict
d=json.load(open('/tmp/s1out/s1_data.json')); R=list(csv.DictReader(open('/tmp/s1out/S1_COMPLETE_FILE_MAP.csv',encoding='utf-8',newline='')))
D='2026-12-28'; n=lambda x:f"{x:,}"
NAME=dict(A01='Orchestration, startup, runtime, shutdown',A02='Configuration and effective settings',A03='Database, persistence, migrations, backups',A04='Broker interface, authentication, broker state',A05='Market data, instruments, reference data',A06='Signal intake and webhook lifecycle',A07='Strategies, screening, trade decision',A08='Technical analysis, support and resistance, retest',A09='Entry price, sizing, risk, capital',A10='Order creation, placement, entry protocols',A11='Position management, protection, exits',A12='End of day, square-off, closure, reconciliation',A13='Kill switch, circuit breakers, recovery',A14='Alerts and notifications',A15='Reports, logs, monitoring, evidence',A16='Scheduler, cron registry, job control',A17='Deployment, environment, security, dependencies',A18='V3, shadow and allocation extensions',A19='Testing, test infrastructure, validation',A20='Pre-flight orchestration and readiness checks')
C=Counter(r['class'] for r in R); H='HISTORICAL source (no topic owner)'; U='UNKNOWN / NOT ESTABLISHED'
closed=sum(C[t] for t in NAME if t!='A18'); own=closed+C['A18']; assert own+C['S1 only']+C[H]+C[U]==len(R)==1438
sc={}
for r in R:
    if r['path'].startswith('scripts/'): sc[r['class']]=sc.get(r['class'],0)+1
o=[]; w=o.append
w(f"""# S1 — Repository and complete file map

**Status:** DRAFT — working package of synthesis item S1, for ChatGPT's review. Not committed; nothing in it is approved.
**Date:** {D}
**Revision history:** First version, {D}: written by Claude after the closure of A19.
**Purpose and scope:** The complete map of the tracked files of the legacy repository at the fixed baseline: every path once, with the owner that the Master System Investigation Index gives it, the `scripts/` crosswalk, and the reconciliation of the counts. It re-bases the old file map (SRC-41) from `e7bf477` to `970aabf`. It is a map only: it moves no ownership, changes no topic record, finding or index entry, and says nothing on how a file behaves.
**Source:** trading-system-prod-snapshot, commit `{d['base']}` (D-21; Source Inventory, SRC-10), its list of files only; the Master System Investigation Index; the approved records of the 19 closed topics; the Source Inventory; the old file map `02_REPOSITORY_AND_FILE_MAP.md` (SRC-41).
**Related documents:** Documents 04, 07 and 08; the Master System Investigation Index, rules 1, 7, 8, 11 and 12, section 4 and Appendix A; the Decision Register, D-07, D-12, D-21, D-74 (A1), D-77, D-79 and D-80.

The map itself is the table `S1_COMPLETE_FILE_MAP_{D}.csv`, one row for each path. This document explains it, adds it up and lists what is open.

## 1. Result in short

- FACT: the baseline holds {n(len(R))} tracked files. All of them are in the map, each once.
- {n(own)} have a topic owner: {n(closed)} in the 19 closed topics and {C['A18']} in A18, which is SKIPPED / NOT EXAMINED (D-79).
- {C[H]} are the legacy project's own documents, which the index gives to no topic (rule 11). {C['S1 only']} package markers stand in S1 only.
- {C[U]} package markers are named by no index entry. Their owner is UNKNOWN / NOT ESTABLISHED and OPEN FOR RAMA (section 8).
- Appendix A of the index agrees with the baseline: the same 88 files under `scripts/`, the same counts.
- The old map names every Python file of the baseline, and 23 more that the baseline does not hold (section 7).

## 2. Method

1. The paths come from Git's own list of the baseline commit (`git ls-tree -r`), not from a folder on disk. No legacy file was opened for S1, and nothing was run. All entries are ordinary files; there is no link and no submodule.
2. A program gives each path one class, in this order: a file that an index entry names; for `scripts/`, Appendix A; the index's own rules for package markers (section 4, S1) and for legacy documents (rule 11); then a folder that an index entry gives as a whole. A folder never overrides a named file (rule 1). A path that nothing names is UNKNOWN / NOT ESTABLISHED; its folder name is not taken as proof of an owner.
3. The program checks that every file and folder it gives to a topic stands in the "Paths" line of that index entry or in Appendix A, and compares the result with the approved source inventories of the 19 closed topics, Appendix A, the Source Inventory and the old map. All 24 checks pass.

## 3. Limits

- That a file exists at the baseline says nothing about its use. Whether it was installed, started or used in production is UNKNOWN / NOT ESTABLISHED unless a topic record says otherwise.
- The file type is taken from the file name only. The function of a script is the text of Appendix A: preliminary, from the script's own documentation, not verified behaviour (rule 12). For the other files, the topic's own source inventory gives their role.
- Files that Git does not track are not in the map. The runtime folders `data_store/` and `logs/` hold no tracked file.
- The examination column repeats what the topic records say. S1 itself examined no file.

## 4. How to read the map

| Column | Meaning |
|---|---|
| `no`, `path` | Running number and path, in Git's order |
| `git_mode`, `git_object_id` | From Git's list; the object id fixes the content. Withheld for the three D-07 paths |
| `file_type` | From the file name only |
| `class` | The owning topic, or `S1 only`, `{H}`, or `{U}` |
| `basis` | Why: a file or a folder in the index entry, Appendix A, index section 4 or rule 11, or no entry |
| `examination` | What the topic records say was done with the file |
| `note` | Empty file, package marker, or another point |

## 5. Counts and ownership

### 5.1 By class

| Class | Subject | Files | of them in `scripts/` | Status |
|---|---|---:|---:|---|""")
for t in NAME: w(f"| {t} | {NAME[t]} | {C[t]} | {sc.get(t,0)} | {'SKIPPED / NOT EXAMINED (D-79)' if t=='A18' else 'closed'} |")
w(f"| **With a topic owner** | | **{own}** | **{sum(v for k,v in sc.items() if k in NAME)}** | {closed} closed, {C['A18']} skipped |")
w(f"| S1 only | package markers | {C['S1 only']} | {sc.get('S1 only',0)} | listed here only |")
docs=sum(r['path'].startswith('docs/') for r in R)
w(f"| {H} | the legacy project's own documents (rule 11): `docs/` {docs}, eight single files | {C[H]} | 0 | not topics |")
w(f"| {U} | package markers without an index entry | {C[U]} | 0 | OPEN FOR RAMA |")
w(f"| **All tracked files** | | **{n(len(R))}** | **88** | |")
w("\n### 5.2 By examination\n\nThese are the statements of the topic records. A closed topic without a separate line here records the depth of its reading in its own STUDY and AUDIT.\n\n| Examination | Topics | Files |\n|---|---|---:|")
ex=defaultdict(list)
for r in R: ex[r['examination']].append(r['class'])
order=sorted(ex,key=lambda k:(k.startswith('owner'),k.startswith('listed'),k.startswith('not ex'),k.startswith('NOT'),k.startswith('SKIP'),-len(ex[k])))
for k in order:
    s=sorted(set(ex[k])); lab='A01 to A14, A16, A17, A20' if k=='closed topic: depth in its record' else 'A02 (2), HISTORICAL (1)' if k.startswith('NOT') else 'HISTORICAL' if s==[H] else s[0]
    w(f"| {k} | {lab} | {n(len(ex[k]))} |")
w(f"| **Total** | | **{n(len(R))}** |")
sk=sum(len(ex[k]) for k in ex if 'set aside' in k or 'listed, not read' in k)
w("\nSkipped, set aside, listed only and D-07 files are counted as tracked files, never as inspected ones.\n\n### 5.3 By folder\n\n| Folder | Files | Classes |\n|---|---:|---|")
F=defaultdict(Counter)
short={H:'HISTORICAL',U:'UNKNOWN'}
for r in R: F[r['path'].split('/')[0]+'/' if '/' in r['path'] else '(root)'][short.get(r['class'],r['class'])]+=1
assert F['deploy/']
for k in sorted(F): w(f"| {'(repository root)' if k=='(root)' else '`'+k+'`'} | {sum(F[k].values())} | {', '.join(f'{a} {b}' for a,b in sorted(F[k].items()))} |")
w(f"| **Total** | **{n(len(R))}** | {len(F)-1} folders and the root |")
w("""
The counts of the 23 folders are those of the Source Inventory (SRC-11 to SRC-33).

### 5.4 Points behind the counts

- **Package markers.** As the index says (section 4, S1): `scripts/__init__.py` and the empty markers of `capital/`, `data/` and `orders/` are in S1 only; `core/__init__.py` and `utils/__init__.py` stay with A01, `strategies/__init__.py` and `screening/__init__.py` with A07, all four provisionally. No folder moves with them. Markers inside a folder that an entry gives as a whole (`ops/`, `reports/`, `regime/` and others) follow that folder.
- **A19.** The map counts 447 files for A19; A19's own records count 448. The difference is `requirements-dev.txt`: the entries of A17 and A19 both name it, and the A19 entry says that the declaration is A17's. It is counted once, under A17; A19 studied it too. `ops_dashboard/tests/` (49 files) belongs to A15's folder and is not in A19's count.
- **Named in more than one entry.** `main.py` (A01), `config/cron_registry.yaml` (A16) and `deploy/token_watcher.sh` (A04) are also mentioned in the "Paths" lines of other topics, for call sites or the boundary. They stay with their owners (rules 1 and 8).
- **D-07.** Three tracked paths fall under D-07: `.env.example` and `config/accounts.csv` (A02) and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` (legacy documents). They are listed by path only and were not opened for S1. What A02 did with its two files stands in A02's record.
- **A18.** Its 21 files stay with A18 in the index and are shown as SKIPPED / NOT EXAMINED: `allocation/` 5, `regime/` 4, `v3_chain/` 9 and three scripts. Skipped is no finding and no statement that they are free of defects (D-79).

## 6. `scripts/` crosswalk

The 88 files under `scripts/` at the baseline against Appendix A of the index: the same files, each once, with the same owners. The function and the declared invocation are Appendix A's words. Source: D = module docstring, H = header comment, N = file name only (INTERPRETATION, low confidence). A declared invocation does not prove that a script ran; a dash does not prove that it was unused (rule 12).

| File (under `scripts/`) | Owner | Function, as Appendix A gives it | Source | Declared invocation |
|---|---|---|---|---|""")
for p in sorted(d['appA']):
    t,f,s,i=d['appA'][p]; w(f"| `{p[8:]}` | {t} | {f} | {s} | {i} |")
c2=Counter(v[0] for v in d['appA'].values())
w("\nFiles per owner: "+", ".join(f"{t} {c2[t]}" for t in sorted(c2))+". Total 88. A09, A10 and A11 own none. The three scripts of A18 are SKIPPED / NOT EXAMINED.")
w(f"""
## 7. Reconciliation with the old map (SRC-41)

The old map describes a testing tree at `e7bf477` with changes that were not committed. That commit is not in the legacy repository's clone, so the two trees cannot be compared file by file; the old map was used as text. It stays unchanged as a HISTORICAL record (Document 08, section 9).

| Point | Old map | Baseline | Result |
|---|---:|---:|---|
| Python files | 757 (200 described, 557 only listed) | 734 | all 734 are named in the old map; 23 are only in the old map |
| All files | 1,465 | {n(len(R))} | the counts are on different bases: files in a folder against files tracked by Git |
| Other files | 708 | {n(len(R)-734)} | the old map does not list them: which ones differ is UNKNOWN / NOT ESTABLISHED |

The 23 Python files that only the old map names: the 12 files of a folder `sr_shadow/`; `sr_shadow_evaluate` and `sr_shadow_mutation_check` in `scripts/`; and nine files in `tests/unit/`: `sr_shadow_testkit`, `test_force_qty_override_17sep` and seven `test_sr_shadow_*` files. They are not part of the baseline and have no owner here. For every folder, the old count less these files is the baseline's count.

Line counts: of the 200 modules that the old map describes, 161 have the same number of lines in the approved topic inventories, 35 have no figure there to compare (11 of them are not in the baseline), and four differ:

| File | Old map | Baseline (topic inventory) |
|---|---:|---:|""")
assert len(d['same'])==161 and len(d['nocomp'])==35
for a,b,c in d['differ']: w(f"| `{a}` | {n(b)} | {n(c)} |")
print('nocomp not in tree',[x for x in d['nocomp'] if x not in d['tree']],file=sys.stderr)
w(f"""
Equal line counts do not prove equal content. The descriptions and line numbers of the old map are not taken over; the topic records are the source for what a file does.

## 8. Open points

| No. | Point | Status |
|---|---|---|
| S1-1 | `alerts/__init__.py`: no index entry names it. It holds one comment line. D-74 (A1) gave it no owner and left its place in the map to S1; A14 read it. | UNKNOWN / NOT ESTABLISHED (owner); OPEN FOR RAMA |
| S1-2 | `broker/__init__.py`: no index entry names it. It holds one comment line. A04's inventory records it for S1 and proposes no change of ownership; A04 read it. | UNKNOWN / NOT ESTABLISHED (owner); OPEN FOR RAMA |
| S1-3 | `signals/__init__.py`: no index entry names it. It is empty. A06's approved records and the Topic Completion Register list it with A06's files. | UNKNOWN / NOT ESTABLISHED (owner in the index); OPEN FOR RAMA |
| S1-4 | The class for the 482 legacy documents, "{H}", is S1's wording for index rule 11. It creates no owner. | for ChatGPT's review |
| S1-5 | Document 07 names no folder and no file names for S1 to S5. | OPEN FOR RAMA |

Suggestion for S1-1 to S1-3 (INTERPRETATION, not applied): follow the index's own pattern for package markers. The empty `signals/__init__.py` would stand in S1 only, like the empty markers of `capital/`, `data/` and `orders/`; the two with one comment line would go provisionally to the topic that owns the folder's other files, `alerts/__init__.py` to A14 and `broker/__init__.py` to A04. The other choice is to leave the three as they are. Neither changes a finding.

## 9. Evidence, and how to check it

| File | What it holds |
|---|---|
| `S1_COMPLETE_FILE_MAP_{D}.csv` | the map: {n(len(R))} rows |
| `evidence/S1_INVENTORY_PROGRAM_{D}.txt` | the program (Python, standard library only), with every rule it uses |
| `evidence/S1_CHECK_RESULTS_{D}.txt` | the output of the program: the 24 checks, totals and lists |

- The list of paths: `git ls-tree -r --name-only --full-tree {d['base']}` gives {n(len(R))} lines. SHA-256 of that output: `{d['listing_sha']}`. The column `path` of the map, one path per line, gives the same value.
- One file: `git ls-tree {d['base']} -- <path>` gives the mode and the object id of its row.
- All of it: `python3 -I S1_INVENTORY_PROGRAM_{D}.txt <clone of the legacy repository> <algocore_system> <output folder>`.""")
open(sys.argv[1],'w').write("\n".join(o)+"\n")
