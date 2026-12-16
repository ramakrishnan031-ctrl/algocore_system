STATUS: DONE (16-Dec-2026 18:54 IST; 504 rows)

Method. By script, then every difference read: tools/g_check.py parses the intent-sources file (section 2 rows, section 6 mapping) and every local definition row (writer IDs in their draft's section 9, checker IDs in their check's section D), splitting table cells on unescaped pipes only, and tests per IS row: the local IDs mapped to it equal the IDs its citing cell names; the source cell (abbreviations folded back) and the quote equal the first defining row; every mapped ID's records cell appears; every other table row keyed by the ID appears as a check note; the parts and the subsection (2.1 to 2.9) follow from the IDs; two IDs share a number only for the same file(s) and line list; no two rows hold the same passage. tools/g_kind.py classifies each source by its file (code, configuration, document, test, project record) against the row's kind and label and lists every date and every undated row with a date-like text; tools/g_ops9.py lists the operations that change section 9 source rows in the AUDIT; tools/g_notes.py the check notes carried; tools/g_au6.py the AU6 records citing each AU6 source; tools/g_f1.py the F-1 test; tools/g_ic.py, tools/g_rs.py, tools/g_fam.py sections 3, 4 and 5; tools/g_ranges.py the mapping of ranges of local IDs. Outputs in tools/out/g/. Verdicts: CORRECTED where a cell of the row differs from its defining row or from an upheld correction of that row, or mischaracterises the source (plan 6.6); CONFIRMED otherwise.

| IS-nnn | verdict | note |
|---|---|---|
| IS-001 | CONFIRMED | L64 (2.1); AU1-IS-007, AU2-IS-012 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "22-Jul" |
| IS-002 | CONFIRMED | L65 (2.1); AU1-IS-017, AU2-IS-034 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-003 | CORRECTED | AC-024. L66 (2.1); AU1-IS-021, AU7-IS-032 mapped once (same file(s) and line list). AU7-IS-032: AU7 check D correction 4 added by AU7-OP-066 is not carried |
| IS-004 | CONFIRMED | L67 (2.1); AU1-IS-029, AU4-IS-041, AU7-IS-035 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-005 | CONFIRMED | L68 (2.1); AU2-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-006 | CONFIRMED | L69 (2.1); AU2-IS-035, AU5-IS-019 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-007 | CONFIRMED | L70 (2.1); AU2-IS-048, AU5-IS-049 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "25-Jun-2026" |
| IS-008 | CONFIRMED | L71 (2.1); AU2-IS-055, AU7-IS-015 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-009 | CONFIRMED | L72 (2.1); AU2C-IS-013, AU4-IS-074 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-010 | CONFIRMED | L73 (2.1); AU4-IS-028, AU7-IS-040 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-011 | CONFIRMED | L74 (2.1); AU4-IS-034, AU7-IS-041 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-012 | CONFIRMED | L75 (2.1); AU4-IS-036, AU7-IS-004 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-013 | CONFIRMED | L76 (2.1); AU4-IS-049, AU7-IS-050 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-014 | CORRECTED | AC-023. L77 (2.1); AU4-IS-084 mapped once. date: gives only the first of two dates the cell names (11-Nov-2026 for A03-31; 30-Nov-2026 for A08-23) |
| IS-015 | CONFIRMED | L78 (2.1); AU4C-IS-003, AU7C-IS-010 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-016 | CORRECTED | AC-023. L79 (2.1); AU5-IS-002, AU7C-IS-006 mapped once (same file(s) and line list). date: "4-Aug" is the planned flip the comment names, not the source's date; right: not stated |
| IS-017 | CONFIRMED | L80 (2.1); AU5-IS-006, AU7-IS-009 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-018 | CONFIRMED | L81 (2.1); AU5-IS-026, AU7-IS-034 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-019 | CONFIRMED | L82 (2.1); AU5-IS-041, AU7C-IS-002 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-020 | CONFIRMED | L83 (2.1); AU5-IS-062, AU7-IS-023 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-021 | CONFIRMED | L89 (2.2); AU1-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-022 | CONFIRMED | L90 (2.2); AU1-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-023 | CONFIRMED | L91 (2.2); AU1-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-024 | CORRECTED | AC-022. L92 (2.2); AU1-IS-004 mapped once. docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-025 | CONFIRMED | L93 (2.2); AU1-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated"; AU1-IS-005: file:lines in the quote cell are the draft's (L2852-2857, L2858-2860); both AU1 check notes are carried and the second states the corrected lines in full (the first is cut at 400 characters) |
| IS-026 | CONFIRMED | L94 (2.2); AU1-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-027 | CONFIRMED | L95 (2.2); AU1-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "2026-07-22" |
| IS-028 | CONFIRMED | L96 (2.2); AU1-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "22-Jul" |
| IS-029 | CONFIRMED | L97 (2.2); AU1-IS-010 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-030 | CONFIRMED | L98 (2.2); AU1-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-031 | CONFIRMED | L99 (2.2); AU1-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-032 | CONFIRMED | L100 (2.2); AU1-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-033 | CONFIRMED | L101 (2.2); AU1-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-034 | CORRECTED | AC-020. L102 (2.2); AU1-IS-015 mapped once. quote cut at an escaped pipe (defining row AU1 L1160); its remainder stands in the citing cell |
| IS-035 | CONFIRMED | L103 (2.2); AU1-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-036 | CONFIRMED | L104 (2.2); AU1-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-037 | CONFIRMED | L105 (2.2); AU1-IS-019 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-038 | CONFIRMED | L106 (2.2); AU1-IS-020 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-039 | CONFIRMED | L107 (2.2); AU1-IS-022 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-040 | CONFIRMED | L108 (2.2); AU1-IS-023 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-041 | CORRECTED | AC-020. L109 (2.2); AU1-IS-024 mapped once. quote cut at an escaped pipe (defining row AU1 L1169); its remainder stands in the citing cell |
| IS-042 | CONFIRMED | L110 (2.2); AU1-IS-025 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-043 | CONFIRMED | L111 (2.2); AU1-IS-026 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-044 | CONFIRMED | L112 (2.2); AU1-IS-027 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-045 | CONFIRMED | L113 (2.2); AU1-IS-028 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-046 | CORRECTED | AC-023. L114 (2.2); AU1-IS-030 mapped once. date: "not stated" although the file name dates the source (2026-07-24), as other rows of the same kind carry |
| IS-047 | CONFIRMED | L115 (2.2); AU1-IS-031 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-048 | CONFIRMED | L116 (2.2); AU1-IS-032 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-049 | CONFIRMED | L117 (2.2); AU1-IS-033 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-050 | CONFIRMED | L118 (2.2); AU1-IS-034 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-051 | CONFIRMED | L119 (2.2); AU1-IS-035 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-052 | CORRECTED | AC-022. L120 (2.2); AU1-IS-036 mapped once. code docstring typed "document" |
| IS-053 | CONFIRMED | L121 (2.2); AU1-IS-037 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated"; AU1-IS-037: the quote is the draft's; the check notes stating the omitted leading words are carried |
| IS-054 | CONFIRMED | L122 (2.2); AU1-IS-038 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-055 | CONFIRMED | L123 (2.2); AU1-IS-039 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-056 | CONFIRMED | L124 (2.2); AU1-IS-040 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-057 | CONFIRMED | L125 (2.2); AU1-IS-041 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-058 | CONFIRMED | L126 (2.2); AU1-IS-042 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "2026-07-22" |
| IS-059 | CONFIRMED | L127 (2.2); AU1-IS-043 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-060 | CONFIRMED | L128 (2.2); AU1-IS-044 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-061 | CONFIRMED | L129 (2.2); AU1-IS-045 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-062 | CORRECTED | AC-023. L130 (2.2); AU1-IS-046 mapped once. date: "not stated" although the file name dates the source (2026-09-03), as other rows of the same kind carry |
| IS-063 | CONFIRMED | L131 (2.2); AU1-IS-047 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-064 | CONFIRMED | L132 (2.2); AU1-IS-048 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-065 | CONFIRMED | L133 (2.2); AU1-IS-049 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-066 | CONFIRMED | L134 (2.2); AU1-IS-050 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-067 | CONFIRMED | L135 (2.2); AU1-IS-051 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-068 | CONFIRMED | L136 (2.2); AU1-IS-052 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-069 | CONFIRMED | L137 (2.2); AU1-IS-053 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-070 | CONFIRMED | L138 (2.2); AU1-IS-054 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-071 | CONFIRMED | L139 (2.2); AU1-IS-055 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-072 | CONFIRMED | L145 (2.3); AU2-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-073 | CONFIRMED | L146 (2.3); AU2-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-074 | CONFIRMED | L147 (2.3); AU2-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "24-Jun" |
| IS-075 | CONFIRMED | L148 (2.3); AU2-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-076 | CONFIRMED | L149 (2.3); AU2-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-077 | CONFIRMED | L150 (2.3); AU2-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-078 | CONFIRMED | L151 (2.3); AU2-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-079 | CONFIRMED | L152 (2.3); AU2-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-080 | CONFIRMED | L153 (2.3); AU2-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-081 | CONFIRMED | L154 (2.3); AU2-IS-010 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "16-Jul-2026" |
| IS-082 | CONFIRMED | L155 (2.3); AU2-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-083 | CONFIRMED | L156 (2.3); AU2-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-084 | CONFIRMED | L157 (2.3); AU2-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-085 | CONFIRMED | L158 (2.3); AU2-IS-015 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-086 | CONFIRMED | L159 (2.3); AU2-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-087 | CONFIRMED | L160 (2.3); AU2-IS-017 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-088 | CONFIRMED | L161 (2.3); AU2-IS-019 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-089 | CONFIRMED | L162 (2.3); AU2-IS-020 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-090 | CONFIRMED | L163 (2.3); AU2-IS-021 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-091 | CONFIRMED | L164 (2.3); AU2-IS-022 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-092 | CONFIRMED | L165 (2.3); AU2-IS-023 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-093 | CONFIRMED | L166 (2.3); AU2-IS-024 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-094 | CONFIRMED | L167 (2.3); AU2-IS-025 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "09-Aug-2026" |
| IS-095 | CONFIRMED | L168 (2.3); AU2-IS-026 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-096 | CONFIRMED | L169 (2.3); AU2-IS-027 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-097 | CONFIRMED | L170 (2.3); AU2-IS-028 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-098 | CONFIRMED | L171 (2.3); AU2-IS-029 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-099 | CONFIRMED | L172 (2.3); AU2-IS-030 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "22-Jul-2026" |
| IS-100 | CONFIRMED | L173 (2.3); AU2-IS-031 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-101 | CONFIRMED | L174 (2.3); AU2-IS-032 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-102 | CONFIRMED | L175 (2.3); AU2-IS-033 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-103 | CONFIRMED | L176 (2.3); AU2-IS-036 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-104 | CORRECTED | AC-020. L177 (2.3); AU2-IS-037 mapped once. quote cut at an escaped pipe (defining row AU2 L1519); its remainder stands in the citing cell |
| IS-105 | CONFIRMED | L178 (2.3); AU2-IS-038 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-106 | CONFIRMED | L179 (2.3); AU2-IS-039 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-107 | CONFIRMED | L180 (2.3); AU2-IS-040 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-108 | CONFIRMED | L181 (2.3); AU2-IS-041 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-109 | CONFIRMED | L182 (2.3); AU2-IS-042 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-110 | CONFIRMED | L183 (2.3); AU2-IS-043 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "19-Jun-2026" |
| IS-111 | CORRECTED | AC-022. L184 (2.3); AU2-IS-044 mapped once. a docs/SYSTEM_MAP.md entry typed "test (stated expectation)" (it only names a test) |
| IS-112 | CONFIRMED | L185 (2.3); AU2-IS-045 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "24-Jun-2026" |
| IS-113 | CONFIRMED | L186 (2.3); AU2-IS-046 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "22-Jul" |
| IS-114 | CONFIRMED | L187 (2.3); AU2-IS-047 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-115 | CONFIRMED | L188 (2.3); AU2-IS-049 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-116 | CONFIRMED | L189 (2.3); AU2-IS-050 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-117 | CONFIRMED | L190 (2.3); AU2-IS-051 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-118 | CONFIRMED | L191 (2.3); AU2-IS-052 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-119 | CONFIRMED | L192 (2.3); AU2-IS-053 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "23-Jun" |
| IS-120 | CONFIRMED | L193 (2.3); AU2-IS-054 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-121 | CONFIRMED | L194 (2.3); AU2-IS-056 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-122 | CORRECTED | AC-023. L195 (2.3); AU2-IS-057 mapped once. date: "not stated" although the file name dates the source (22jul2026), as other rows of the same kind carry |
| IS-123 | CONFIRMED | L196 (2.3); AU2-IS-058 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-124 | CONFIRMED | L197 (2.3); AU2-IS-059 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-125 | CONFIRMED | L198 (2.3); AU2-IS-060 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-126 | CONFIRMED | L199 (2.3); AU2-IS-061 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-127 | CONFIRMED | L200 (2.3); AU2-IS-062 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-128 | CONFIRMED | L201 (2.3); AU2-IS-063 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-129 | CONFIRMED | L202 (2.3); AU2-IS-064 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "23-Jun-2026" |
| IS-130 | CONFIRMED | L203 (2.3); AU2-IS-065 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-131 | CONFIRMED | L204 (2.3); AU2-IS-066 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-132 | CONFIRMED | L205 (2.3); AU2-IS-067 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-133 | CONFIRMED | L206 (2.3); AU2-IS-068 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated"; AU2-IS-068: the AU2 check note (the further quote, L2811-2812, and RQ-50) is carried |
| IS-134 | CONFIRMED | L207 (2.3); AU2-IS-069 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-135 | CONFIRMED | L208 (2.3); AU2-IS-070 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-136 | CONFIRMED | L209 (2.3); AU2-IS-071 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-137 | CONFIRMED | L215 (2.4); AU3-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-138 | CONFIRMED | L216 (2.4); AU3-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-139 | CONFIRMED | L217 (2.4); AU3-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-140 | CONFIRMED | L218 (2.4); AU3-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-141 | CONFIRMED | L219 (2.4); AU3-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-142 | CONFIRMED | L220 (2.4); AU3-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-143 | CONFIRMED | L221 (2.4); AU3-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-144 | CONFIRMED | L222 (2.4); AU3-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-145 | CONFIRMED | L223 (2.4); AU3-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-146 | CONFIRMED | L224 (2.4); AU3-IS-010 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-147 | CONFIRMED | L225 (2.4); AU3-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-148 | CONFIRMED | L226 (2.4); AU3-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-149 | CONFIRMED | L227 (2.4); AU3-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-150 | CONFIRMED | L228 (2.4); AU3-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-151 | CONFIRMED | L229 (2.4); AU3-IS-015 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-152 | CONFIRMED | L230 (2.4); AU3-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-153 | CONFIRMED | L231 (2.4); AU3-IS-017 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-154 | CONFIRMED | L232 (2.4); AU3-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-155 | CONFIRMED | L233 (2.4); AU3-IS-019 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-156 | CONFIRMED | L234 (2.4); AU3-IS-020 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-157 | CONFIRMED | L235 (2.4); AU3-IS-021 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-158 | CONFIRMED | L236 (2.4); AU3-IS-022 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-159 | CONFIRMED | L237 (2.4); AU3-IS-023 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-160 | CONFIRMED | L238 (2.4); AU3-IS-024 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-161 | CONFIRMED | L239 (2.4); AU3-IS-025 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-162 | CONFIRMED | L240 (2.4); AU3-IS-026 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-163 | CONFIRMED | L241 (2.4); AU3-IS-027 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-164 | CONFIRMED | L242 (2.4); AU3-IS-028 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-165 | CONFIRMED | L243 (2.4); AU3-IS-029 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-166 | CONFIRMED | L244 (2.4); AU3-IS-030 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-167 | CONFIRMED | L245 (2.4); AU3-IS-031 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-168 | CORRECTED | AC-024. L246 (2.4); AU3-IS-032 mapped once. AU3-IS-032: AU3 check D.3's note (stale line references inside the quoted reason; EM L22-L23 stale) added by AU3-OP-080 is not carried |
| IS-169 | CORRECTED | AC-020. L247 (2.4); AU3-IS-033 mapped once. quote cut at an escaped pipe (defining row AU3 L1609); its remainder stands in the citing cell |
| IS-170 | CORRECTED | AC-023. L248 (2.4); AU3-IS-034 mapped once. date: "not stated" although the file name dates the source (05jul2026), as other rows of the same kind carry |
| IS-171 | CORRECTED | AC-020, AC-023. L249 (2.4); AU3-IS-035 mapped once. quote cut at an escaped pipe (defining row AU3 L1611); its remainder stands in the citing cell; date: "not stated" although the file name dates the source (2026-06-01), as other rows of the same kind carry |
| IS-172 | CORRECTED | AC-020. L250 (2.4); AU3-IS-036 mapped once. quote cut at an escaped pipe (defining row AU3 L1612); its remainder stands in the citing cell; N-2: cites the record that IS-493 cites, in another form; open for Claude and Rama (no alignment proposed) |
| IS-173 | CONFIRMED | L251 (2.4); AU3-IS-037 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-174 | CONFIRMED | L252 (2.4); AU3-IS-038 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-175 | CONFIRMED | L253 (2.4); AU3-IS-039 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-176 | CONFIRMED | L254 (2.4); AU3-IS-040 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-177 | CONFIRMED | L255 (2.4); AU3-IS-041 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-178 | CONFIRMED | L256 (2.4); AU3-IS-042 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-179 | CONFIRMED | L257 (2.4); AU3-IS-043 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-180 | CONFIRMED | L258 (2.4); AU3-IS-044 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-181 | CONFIRMED | L259 (2.4); AU3-IS-045 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-182 | CONFIRMED | L260 (2.4); AU3-IS-046 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-183 | CONFIRMED | L261 (2.4); AU3-IS-047 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-184 | CONFIRMED | L262 (2.4); AU3-IS-048 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-185 | CORRECTED | AC-022. L268 (2.5); AU4-IS-001 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-186 | CORRECTED | AC-022. L269 (2.5); AU4-IS-002 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-187 | CORRECTED | AC-022. L270 (2.5); AU4-IS-003 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-188 | CORRECTED | AC-022. L271 (2.5); AU4-IS-004 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-189 | CORRECTED | AC-022. L272 (2.5); AU4-IS-005 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-190 | CORRECTED | AC-022. L273 (2.5); AU4-IS-006 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-191 | CORRECTED | AC-022. L274 (2.5); AU4-IS-007 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-192 | CORRECTED | AC-022. L275 (2.5); AU4-IS-008 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-193 | CORRECTED | AC-022. L276 (2.5); AU4-IS-009 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-194 | CORRECTED | AC-022. L277 (2.5); AU4-IS-010 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-195 | CORRECTED | AC-022. L278 (2.5); AU4-IS-011 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-196 | CORRECTED | AC-022. L279 (2.5); AU4-IS-012 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-197 | CORRECTED | AC-022. L280 (2.5); AU4-IS-013 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-198 | CORRECTED | AC-022. L281 (2.5); AU4-IS-014 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-199 | CORRECTED | AC-022. L282 (2.5); AU4-IS-015 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-200 | CORRECTED | AC-022. L283 (2.5); AU4-IS-016 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-201 | CORRECTED | AC-022. L284 (2.5); AU4-IS-017 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-202 | CORRECTED | AC-022. L285 (2.5); AU4-IS-018 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-203 | CORRECTED | AC-022. L286 (2.5); AU4-IS-019 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-204 | CORRECTED | AC-022. L287 (2.5); AU4-IS-020 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-205 | CORRECTED | AC-022. L288 (2.5); AU4-IS-021 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-206 | CORRECTED | AC-022. L289 (2.5); AU4-IS-022 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-207 | CORRECTED | AC-022. L290 (2.5); AU4-IS-023 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-208 | CORRECTED | AC-022. L291 (2.5); AU4-IS-024 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-209 | CORRECTED | AC-022. L292 (2.5); AU4-IS-025 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-210 | CORRECTED | AC-022. L293 (2.5); AU4-IS-026 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-211 | CORRECTED | AC-022. L294 (2.5); AU4-IS-027 mapped once. SEM docstring or comment typed "configuration" with the configuration label ("sem l" read as "em l") |
| IS-212 | CONFIRMED | L295 (2.5); AU4-IS-029 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-213 | CONFIRMED | L296 (2.5); AU4-IS-030 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-214 | CONFIRMED | L297 (2.5); AU4-IS-031 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-215 | CONFIRMED | L298 (2.5); AU4-IS-032 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-216 | CONFIRMED | L299 (2.5); AU4-IS-033 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-217 | CONFIRMED | L300 (2.5); AU4-IS-035 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-218 | CORRECTED | AC-024. L301 (2.5); AU4-IS-037 mapped once. AU4-IS-037: file:lines stay "KS L1600-1603, L1642-1648"; AU4-OP-043 (AU4 check D correction 3; RESOLUTION 6 (AU4)) gives "KS L1642-1646" |
| IS-219 | CONFIRMED | L302 (2.5); AU4-IS-038 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-220 | CONFIRMED | L303 (2.5); AU4-IS-039 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-221 | CONFIRMED | L304 (2.5); AU4-IS-040 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-222 | CONFIRMED | L305 (2.5); AU4-IS-042 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-223 | CORRECTED | AC-024. L306 (2.5); AU4-IS-043 mapped once. AU4-IS-043: AU4 check D correction 1 ("populated for symmetry" is the contradicted part) added by AU4-OP-044 is not carried |
| IS-224 | CONFIRMED | L307 (2.5); AU4-IS-044 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-225 | CONFIRMED | L308 (2.5); AU4-IS-045 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-226 | CONFIRMED | L309 (2.5); AU4-IS-046 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-227 | CONFIRMED | L310 (2.5); AU4-IS-047 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-228 | CONFIRMED | L311 (2.5); AU4-IS-048 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-229 | CONFIRMED | L312 (2.5); AU4-IS-050 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-230 | CONFIRMED | L313 (2.5); AU4-IS-051 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-231 | CONFIRMED | L314 (2.5); AU4-IS-052 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-232 | CONFIRMED | L315 (2.5); AU4-IS-053 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-233 | CONFIRMED | L316 (2.5); AU4-IS-054 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-234 | CONFIRMED | L317 (2.5); AU4-IS-055 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-235 | CONFIRMED | L318 (2.5); AU4-IS-056 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-236 | CONFIRMED | L319 (2.5); AU4-IS-057 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-237 | CONFIRMED | L320 (2.5); AU4-IS-058 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-238 | CONFIRMED | L321 (2.5); AU4-IS-059 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-239 | CONFIRMED | L322 (2.5); AU4-IS-060 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-240 | CONFIRMED | L323 (2.5); AU4-IS-061 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-241 | CONFIRMED | L324 (2.5); AU4-IS-062 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-242 | CONFIRMED | L325 (2.5); AU4-IS-063 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-243 | CONFIRMED | L326 (2.5); AU4-IS-064 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-244 | CONFIRMED | L327 (2.5); AU4-IS-065 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-245 | CORRECTED | AC-020. L328 (2.5); AU4-IS-066 mapped once. the escaped pipe inside code is re-escaped (an extra backslash) against the defining row AU4 L1769 |
| IS-246 | CONFIRMED | L329 (2.5); AU4-IS-067 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-247 | CORRECTED | AC-024. L330 (2.5); AU4-IS-068 mapped once. AU4-IS-068: AU4 check D correction 2 (also for XF-22) added by AU4-OP-045 is not carried |
| IS-248 | CONFIRMED | L331 (2.5); AU4-IS-070 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-249 | CONFIRMED | L332 (2.5); AU4-IS-071 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-250 | CONFIRMED | L333 (2.5); AU4-IS-072 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-251 | CORRECTED | AC-022. L334 (2.5); AU4-IS-073 mapped once. code docstring typed "document" |
| IS-252 | CONFIRMED | L335 (2.5); AU4-IS-075 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-253 | CONFIRMED | L336 (2.5); AU4-IS-076 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-254 | CONFIRMED | L337 (2.5); AU4-IS-077 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-255 | CORRECTED | AC-023. L338 (2.5); AU4-IS-078 mapped once. date: "not stated" although the file name dates the source (07jul2026), as other rows of the same kind carry |
| IS-256 | CORRECTED | AC-023. L339 (2.5); AU4-IS-079 mapped once. date: "not stated" although the file name dates the source (25jul2026), as other rows of the same kind carry |
| IS-257 | CONFIRMED | L340 (2.5); AU4-IS-080 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-258 | CONFIRMED | L341 (2.5); AU4-IS-081 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-259 | CORRECTED | AC-023. L342 (2.5); AU4-IS-082 mapped once. date: "not stated" although the file name dates the source (05jul2026), as other rows of the same kind carry |
| IS-260 | CONFIRMED | L343 (2.5); AU4-IS-083 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-261 | CONFIRMED | L344 (2.5); AU4-IS-085 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-262 | CONFIRMED | L345 (2.5); AU4-IS-086 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-263 | CORRECTED | AC-023. L346 (2.5); AU4-IS-087 mapped once. date: "not stated" although the file name dates the source (2026-09-03), as other rows of the same kind carry |
| IS-264 | CONFIRMED | L347 (2.5); AU4-IS-088 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-265 | CONFIRMED | L353 (2.6); AU5-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-266 | CONFIRMED | L354 (2.6); AU5-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-267 | CONFIRMED | L355 (2.6); AU5-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-268 | CONFIRMED | L356 (2.6); AU5-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-269 | CONFIRMED | L357 (2.6); AU5-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-270 | CONFIRMED | L358 (2.6); AU5-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-271 | CONFIRMED | L359 (2.6); AU5-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-272 | CONFIRMED | L360 (2.6); AU5-IS-010 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-273 | CONFIRMED | L361 (2.6); AU5-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-274 | CONFIRMED | L362 (2.6); AU5-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-275 | CONFIRMED | L363 (2.6); AU5-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-276 | CONFIRMED | L364 (2.6); AU5-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-277 | CONFIRMED | L365 (2.6); AU5-IS-015 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-278 | CONFIRMED | L366 (2.6); AU5-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated"; AU5-IS-016: the AU5 check note (the ellipsis over L236; GT-35) is carried |
| IS-279 | CORRECTED | AC-022. L367 (2.6); AU5-IS-017 mapped once. docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-280 | CONFIRMED | L368 (2.6); AU5-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-281 | CONFIRMED | L369 (2.6); AU5-IS-020 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-282 | CONFIRMED | L370 (2.6); AU5-IS-021 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-283 | CONFIRMED | L371 (2.6); AU5-IS-022 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-284 | CONFIRMED | L372 (2.6); AU5-IS-023 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-285 | CONFIRMED | L373 (2.6); AU5-IS-024 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-286 | CONFIRMED | L374 (2.6); AU5-IS-025 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-287 | CONFIRMED | L375 (2.6); AU5-IS-027 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-288 | CONFIRMED | L376 (2.6); AU5-IS-028 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-289 | CONFIRMED | L377 (2.6); AU5-IS-029 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-290 | CONFIRMED | L378 (2.6); AU5-IS-030 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-291 | CONFIRMED | L379 (2.6); AU5-IS-031 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-292 | CONFIRMED | L380 (2.6); AU5-IS-032 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-293 | CONFIRMED | L381 (2.6); AU5-IS-033 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-294 | CONFIRMED | L382 (2.6); AU5-IS-034 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-295 | CONFIRMED | L383 (2.6); AU5-IS-035 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-296 | CONFIRMED | L384 (2.6); AU5-IS-036 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-297 | CONFIRMED | L385 (2.6); AU5-IS-037 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-298 | CONFIRMED | L386 (2.6); AU5-IS-038 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-299 | CONFIRMED | L387 (2.6); AU5-IS-039 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-300 | CONFIRMED | L388 (2.6); AU5-IS-040 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-301 | CONFIRMED | L389 (2.6); AU5-IS-042 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-302 | CONFIRMED | L390 (2.6); AU5-IS-043 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-303 | CORRECTED | AC-020. L391 (2.6); AU5-IS-044 mapped once. quote cut at an escaped pipe (defining row AU5 L1606); its remainder stands in the citing cell |
| IS-304 | CONFIRMED | L392 (2.6); AU5-IS-045 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-305 | CONFIRMED | L393 (2.6); AU5-IS-046 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-306 | CONFIRMED | L394 (2.6); AU5-IS-047 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-307 | CONFIRMED | L395 (2.6); AU5-IS-048 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-308 | CONFIRMED | L396 (2.6); AU5-IS-050 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-309 | CONFIRMED | L397 (2.6); AU5-IS-051 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-310 | CORRECTED | AC-023. L398 (2.6); AU5-IS-052 mapped once. date: "04-Aug" is the flip the passage names; right: not stated |
| IS-311 | CORRECTED | AC-023. L399 (2.6); AU5-IS-053 mapped once. date: "4-Aug" is the flip the passage names; the file is dated 01aug2026 in its name |
| IS-312 | CONFIRMED | L400 (2.6); AU5-IS-054 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "2026-07-26" |
| IS-313 | CONFIRMED | L401 (2.6); AU5-IS-055 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-314 | CONFIRMED | L402 (2.6); AU5-IS-056 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-315 | CONFIRMED | L403 (2.6); AU5-IS-057 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-316 | CONFIRMED | L404 (2.6); AU5-IS-058 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated"; AU5-IS-058: the AU5 check note (the later AU5C-IS-004) is carried |
| IS-317 | CONFIRMED | L405 (2.6); AU5-IS-059 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "23-Aug-2026" |
| IS-318 | CONFIRMED | L406 (2.6); AU5-IS-060 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "2026-06-15" |
| IS-319 | CONFIRMED | L407 (2.6); AU5-IS-061 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "2026-06-15" |
| IS-320 | CONFIRMED | L408 (2.6); AU5-IS-063 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-321 | CONFIRMED | L409 (2.6); AU5-IS-064 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-322 | CONFIRMED | L410 (2.6); AU5-IS-065 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "23-Aug-2026" |
| IS-323 | CORRECTED | AC-023. L411 (2.6); AU5-IS-066 mapped once. date: "not stated" although the file name dates the source (30jul2026), as other rows of the same kind carry |
| IS-324 | CONFIRMED | L412 (2.6); AU5-IS-067 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-325 | CORRECTED | AC-021. L418 (2.7); AU6-IS-001 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-001: SH-30 |
| IS-326 | CORRECTED | AC-021. L419 (2.7); AU6-IS-002 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-002: SH-01, SH-06, SH-15, SH-30, SH-38 |
| IS-327 | CORRECTED | AC-021. L420 (2.7); AU6-IS-003 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-003: SH-30 |
| IS-328 | CORRECTED | AC-020, AC-021. L421 (2.7); AU6-IS-004 mapped once. quote cut at an escaped pipe (defining row AU6 L759); its remainder stands in the citing cell; records citing it given as "-"; the AU6 records citing AU6-IS-004: SH-02, SH-05, SH-08 |
| IS-329 | CORRECTED | AC-021. L422 (2.7); AU6-IS-005 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-005: SH-01 |
| IS-330 | CORRECTED | AC-021. L423 (2.7); AU6-IS-006 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-006: SH-01 |
| IS-331 | CORRECTED | AC-021. L424 (2.7); AU6-IS-007 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-007: SH-03, SH-04, SH-45, SH-56 |
| IS-332 | CORRECTED | AC-021. L425 (2.7); AU6-IS-008 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-008: SH-04 |
| IS-333 | CORRECTED | AC-021. L426 (2.7); AU6-IS-009 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-009: SH-05, SH-08, SH-56 |
| IS-334 | CORRECTED | AC-021. L427 (2.7); AU6-IS-010 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-010: SH-05, SH-55 |
| IS-335 | CORRECTED | AC-021. L428 (2.7); AU6-IS-011 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-011: SH-03, SH-06, SH-08, SH-46, SH-55 |
| IS-336 | CORRECTED | AC-021. L429 (2.7); AU6-IS-012 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-012: SH-03, SH-07, SH-31, SH-34, SH-46, SH-55 |
| IS-337 | CORRECTED | AC-021. L430 (2.7); AU6-IS-013 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-013: SH-09 |
| IS-338 | CORRECTED | AC-021. L431 (2.7); AU6-IS-014 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-014: SH-11, SH-13, SH-47 |
| IS-339 | CORRECTED | AC-021. L432 (2.7); AU6-IS-015 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-015: SH-11 |
| IS-340 | CORRECTED | AC-021. L433 (2.7); AU6-IS-016 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-016: SH-12 |
| IS-341 | CORRECTED | AC-021. L434 (2.7); AU6-IS-017 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-017: SH-16, SH-17, SH-26, SH-33, SH-50, SH-51 |
| IS-342 | CORRECTED | AC-021. L435 (2.7); AU6-IS-018 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-018: SH-16, SH-17, SH-18, SH-21, SH-25, SH-26, SH-51, SH-54 |
| IS-343 | CORRECTED | AC-021. L436 (2.7); AU6-IS-019 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-019: SH-20, SH-24 |
| IS-344 | CORRECTED | AC-021. L437 (2.7); AU6-IS-020 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-020: SH-17, SH-18, SH-19, SH-21, SH-22, SH-23 |
| IS-345 | CORRECTED | AC-021. L438 (2.7); AU6-IS-021 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-021: SH-22, SH-35, SH-42, SH-43 |
| IS-346 | CORRECTED | AC-021. L439 (2.7); AU6-IS-022 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-022: SH-23, SH-35, SH-39, SH-44 |
| IS-347 | CORRECTED | AC-021. L440 (2.7); AU6-IS-023 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-023: SH-13, SH-14, SH-24 |
| IS-348 | CORRECTED | AC-021. L441 (2.7); AU6-IS-024 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-024: SH-16 |
| IS-349 | CORRECTED | AC-021. L442 (2.7); AU6-IS-025 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-025: SH-01, SH-30, SH-38 |
| IS-350 | CORRECTED | AC-021. L443 (2.7); AU6-IS-026 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-026: SH-02, SH-07, SH-23, SH-46, SH-47 |
| IS-351 | CORRECTED | AC-021. L444 (2.7); AU6-IS-027 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-027: SH-03, SH-28, SH-40 |
| IS-352 | CORRECTED | AC-021. L445 (2.7); AU6-IS-028 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-028: SH-03, SH-11, SH-15, SH-45, SH-46, SH-48, SH-53 |
| IS-353 | CORRECTED | AC-021, AC-023. L446 (2.7); AU6-IS-029 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-029: SH-06, SH-09; date: "not stated" although the file name dates the source (25jul2026), as other rows of the same kind carry |
| IS-354 | CORRECTED | AC-021, AC-022. L447 (2.7); AU6-IS-030 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-030: SH-04, SH-26, SH-27, SH-32, SH-51, SH-53; code docstring typed "document" |
| IS-355 | CORRECTED | AC-021. L448 (2.7); AU6-IS-031 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-031: SH-17, SH-26, SH-33 |
| IS-356 | CORRECTED | AC-021. L449 (2.7); AU6-IS-032 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-032: SH-19, SH-52 |
| IS-357 | CORRECTED | AC-021. L450 (2.7); AU6-IS-033 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-033: SH-03, SH-14, SH-28, SH-31, SH-40 |
| IS-358 | CORRECTED | AC-021. L451 (2.7); AU6-IS-034 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-034: SH-19, SH-22, SH-42, SH-43, SH-44, SH-52 |
| IS-359 | CORRECTED | AC-021. L452 (2.7); AU6-IS-035 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-035: SH-07, SH-15, SH-45, SH-47, SH-48, SH-55 |
| IS-360 | CORRECTED | AC-021, AC-022. L453 (2.7); AU6-IS-036 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-036: SH-11; code comment typed "configuration" with the configuration label |
| IS-361 | CORRECTED | AC-021. L454 (2.7); AU6-IS-037 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-037: SH-18 |
| IS-362 | CORRECTED | AC-021. L455 (2.7); AU6-IS-038 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-038: SH-24, SH-43, SH-50 |
| IS-363 | CORRECTED | AC-021. L456 (2.7); AU6-IS-039 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-039: SH-01, SH-47 |
| IS-364 | CORRECTED | AC-021. L457 (2.7); AU6-IS-041 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-041: SH-11, SH-22 |
| IS-365 | CORRECTED | AC-021. L458 (2.7); AU6-IS-042 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-042: SH-36, SH-37 |
| IS-366 | CORRECTED | AC-021. L459 (2.7); AU6-IS-043 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-043: SH-18, SH-19, SH-22, SH-23, SH-25, SH-54 |
| IS-367 | CORRECTED | AC-021, AC-022. L460 (2.7); AU6-IS-044 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-044: SH-24; code comment typed "configuration" with the configuration label |
| IS-368 | CORRECTED | AC-021, AC-022. L461 (2.7); AU6-IS-045 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-045: SH-16, SH-21; docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-369 | CORRECTED | AC-021, AC-022. L462 (2.7); AU6-IS-046 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-046: SH-32; docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-370 | CORRECTED | AC-021. L463 (2.7); AU6-IS-047 mapped once. records citing it given as "-"; the AU6 records citing AU6-IS-047: SH-09, SH-45, SH-48 |
| IS-371 | CORRECTED | AC-024. L469 (2.8); AU7-IS-001 mapped once. AU7-IS-001: file:lines stay "L1526-1532"; AU7-OP-062 (AU7 check D correction 2; RESOLUTION 6 (AU7)) gives "L1526-1531 (L1532 continues)" |
| IS-372 | CONFIRMED | L470 (2.8); AU7-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-373 | CORRECTED | AC-024. L471 (2.8); AU7-IS-003 mapped once. AU7-IS-003: AU7 check D correction 1 added by AU7-OP-063 is not carried |
| IS-374 | CONFIRMED | L472 (2.8); AU7-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-375 | CONFIRMED | L473 (2.8); AU7-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-376 | CONFIRMED | L474 (2.8); AU7-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-377 | CONFIRMED | L475 (2.8); AU7-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-378 | CONFIRMED | L476 (2.8); AU7-IS-010 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-379 | CONFIRMED | L477 (2.8); AU7-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-380 | CONFIRMED | L478 (2.8); AU7-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "2026-04-25" |
| IS-381 | CONFIRMED | L479 (2.8); AU7-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-382 | CONFIRMED | L480 (2.8); AU7-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-383 | CONFIRMED | L481 (2.8); AU7-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-384 | CONFIRMED | L482 (2.8); AU7-IS-017 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-385 | CONFIRMED | L483 (2.8); AU7-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-386 | CORRECTED | AC-024. L484 (2.8); AU7-IS-019 mapped once. AU7-IS-019: AU7 check D correction 3 added by AU7-OP-064 is not carried |
| IS-387 | CONFIRMED | L485 (2.8); AU7-IS-020 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-388 | CONFIRMED | L486 (2.8); AU7-IS-021 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-389 | CONFIRMED | L487 (2.8); AU7-IS-022 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-390 | CONFIRMED | L488 (2.8); AU7-IS-024 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-391 | CONFIRMED | L489 (2.8); AU7-IS-025 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-392 | CONFIRMED | L490 (2.8); AU7-IS-026 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-393 | CORRECTED | AC-024. L491 (2.8); AU7-IS-027 mapped once. AU7-IS-027: AU7 check D correction 5 added by AU7-OP-065 is not carried |
| IS-394 | CONFIRMED | L492 (2.8); AU7-IS-028 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-395 | CONFIRMED | L493 (2.8); AU7-IS-029 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-396 | CONFIRMED | L494 (2.8); AU7-IS-030 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-397 | CONFIRMED | L495 (2.8); AU7-IS-031 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-398 | CONFIRMED | L496 (2.8); AU7-IS-033 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-399 | CONFIRMED | L497 (2.8); AU7-IS-036 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-400 | CONFIRMED | L498 (2.8); AU7-IS-037 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-401 | CORRECTED | AC-022. L499 (2.8); AU7-IS-038 mapped once. code comment typed "configuration" with the configuration label |
| IS-402 | CONFIRMED | L500 (2.8); AU7-IS-039 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-403 | CONFIRMED | L501 (2.8); AU7-IS-042 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-404 | CONFIRMED | L502 (2.8); AU7-IS-043 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-405 | CONFIRMED | L503 (2.8); AU7-IS-044 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-406 | CONFIRMED | L504 (2.8); AU7-IS-045 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-407 | CONFIRMED | L505 (2.8); AU7-IS-046 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-408 | CONFIRMED | L506 (2.8); AU7-IS-047 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-409 | CONFIRMED | L507 (2.8); AU7-IS-048 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-410 | CONFIRMED | L508 (2.8); AU7-IS-049 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-411 | CONFIRMED | L509 (2.8); AU7-IS-051, AU7C-IS-001 mapped once (same file(s) and line list); file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-412 | CONFIRMED | L510 (2.8); AU7-IS-052 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-413 | CONFIRMED | L511 (2.8); AU7-IS-053 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-414 | CONFIRMED | L512 (2.8); AU7-IS-054 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-415 | CONFIRMED | L518 (2.9); AU1C-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-416 | CONFIRMED | L519 (2.9); AU1C-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "2026-04-19" |
| IS-417 | CONFIRMED | L520 (2.9); AU1C-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "2026-04-19" |
| IS-418 | CONFIRMED | L521 (2.9); AU1C-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-419 | CONFIRMED | L522 (2.9); AU1C-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-420 | CONFIRMED | L523 (2.9); AU1C-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-421 | CONFIRMED | L524 (2.9); AU1C-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "03-Sep-2026" |
| IS-422 | CONFIRMED | L525 (2.9); AU1C-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "25-Jun" |
| IS-423 | CONFIRMED | L526 (2.9); AU1C-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-424 | CORRECTED | AC-023. L527 (2.9); AU1C-IS-011 mapped once. date: "not stated" although the file name dates the source (22jul2026), as other rows of the same kind carry |
| IS-425 | CONFIRMED | L528 (2.9); AU1C-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-426 | CONFIRMED | L529 (2.9); AU2C-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-427 | CONFIRMED | L530 (2.9); AU2C-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "earlier project record", date "not stated" |
| IS-428 | CONFIRMED | L531 (2.9); AU2C-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "02-Jun-2026" |
| IS-429 | CORRECTED | AC-020. L532 (2.9); AU2C-IS-004 mapped once. quote cut at an escaped pipe (defining row AU2_CHECK L321); its remainder stands in the citing cell |
| IS-430 | CORRECTED | AC-020. L533 (2.9); AU2C-IS-005 mapped once. quote cut at an escaped pipe (defining row AU2_CHECK L322); its remainder stands in the citing cell |
| IS-431 | CONFIRMED | L534 (2.9); AU2C-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-432 | CONFIRMED | L535 (2.9); AU2C-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "14-Jun-2026" |
| IS-433 | CONFIRMED | L536 (2.9); AU2C-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-434 | CONFIRMED | L537 (2.9); AU2C-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-435 | CORRECTED | AC-023. L538 (2.9); AU2C-IS-010 mapped once. date: "19-Jun" is the incident the docstring names; right: not stated |
| IS-436 | CONFIRMED | L539 (2.9); AU2C-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-437 | CONFIRMED | L540 (2.9); AU2C-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-438 | CONFIRMED | L541 (2.9); AU2C-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-439 | CONFIRMED | L542 (2.9); AU2C-IS-017 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "earlier project record", date "2026-09-10" |
| IS-440 | CONFIRMED | L543 (2.9); AU2C-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-441 | CONFIRMED | L544 (2.9); AU2C-IS-019 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "04-Jul-2026" |
| IS-442 | CORRECTED | AC-022. L545 (2.9); AU3C-IS-001 mapped once. docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-443 | CORRECTED | AC-022. L546 (2.9); AU3C-IS-002 mapped once. docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-444 | CORRECTED | AC-022. L547 (2.9); AU3C-IS-003 mapped once. docs/locked_decisions.yaml (a legacy decision document) typed "configuration" with the committed-value label |
| IS-445 | CONFIRMED | L548 (2.9); AU3C-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-446 | CONFIRMED | L549 (2.9); AU3C-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "2026-07-24" |
| IS-447 | CONFIRMED | L550 (2.9); AU3C-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "24-Jul" |
| IS-448 | CONFIRMED | L551 (2.9); AU3C-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "19-Jul" |
| IS-449 | CORRECTED | AC-023. L552 (2.9); AU3C-IS-008 mapped once. date: "not stated" although the file name dates the source (2026-07-24), as other rows of the same kind carry |
| IS-450 | CONFIRMED | L553 (2.9); AU3C-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "25-Jul-2026" |
| IS-451 | CORRECTED | AC-023. L554 (2.9); AU3C-IS-010 mapped once. date: "not stated" although the file name dates the source (01aug2026), as other rows of the same kind carry |
| IS-452 | CONFIRMED | L555 (2.9); AU3C-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "01-Aug-2026" |
| IS-453 | CONFIRMED | L556 (2.9); AU3C-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-454 | CONFIRMED | L557 (2.9); AU3C-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-455 | CONFIRMED | L558 (2.9); AU3C-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-456 | CONFIRMED | L559 (2.9); AU3C-IS-015 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-457 | CORRECTED | AC-023. L560 (2.9); AU3C-IS-016 mapped once. date: "16-Jun" is the date of a commit the passage lists; the document is dated 22jul2026 in its name |
| IS-458 | CONFIRMED | L561 (2.9); AU3C-IS-017 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "2026-04-14" |
| IS-459 | CONFIRMED | L562 (2.9); AU3C-IS-018 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-460 | CONFIRMED | L563 (2.9); AU3C-IS-019 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "comment", date "not stated" |
| IS-461 | CONFIRMED | L564 (2.9); AU4C-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-462 | CONFIRMED | L565 (2.9); AU4C-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-463 | CONFIRMED | L566 (2.9); AU4C-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "12-Aug" |
| IS-464 | CONFIRMED | L567 (2.9); AU4C-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-465 | CORRECTED | AC-020. L568 (2.9); AU4C-IS-006 mapped once. quote cut at an escaped pipe (defining row AU4_CHECK L389); its remainder stands in the citing cell |
| IS-466 | CONFIRMED | L569 (2.9); AU5C-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-467 | CONFIRMED | L570 (2.9); AU5C-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-468 | CORRECTED | AC-020. L571 (2.9); AU5C-IS-003 mapped once. quote cut at an escaped pipe (defining row AU5_CHECK L330); its remainder stands in the citing cell |
| IS-469 | CORRECTED | AC-020. L572 (2.9); AU5C-IS-004 mapped once. quote cut at an escaped pipe (defining row AU5_CHECK L331); its remainder stands in the citing cell |
| IS-470 | CORRECTED | AC-020, AC-023. L573 (2.9); AU5C-IS-005 mapped once. quote cut at an escaped pipe (defining row AU5_CHECK L332); its remainder stands in the citing cell; date: "not stated" although the file name dates the source (21jul2026), as other rows of the same kind carry |
| IS-471 | CONFIRMED | L574 (2.9); AU5C-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-472 | CONFIRMED | L575 (2.9); AU5C-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-473 | CONFIRMED | L576 (2.9); AU5C-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-474 | CONFIRMED | L577 (2.9); AU5C-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "06-Aug-2026" |
| IS-475 | CONFIRMED | L578 (2.9); AU5C-IS-010 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "07-Aug-2026" |
| IS-476 | CORRECTED | AC-023. L579 (2.9); AU5C-IS-011 mapped once. date: "not stated" although the file name dates the source (30jul2026), as other rows of the same kind carry |
| IS-477 | CORRECTED | AC-023. L580 (2.9); AU5C-IS-012 mapped once. date: "08-Jul" is the date of a logged event the passage counts; right: not stated |
| IS-478 | CONFIRMED | L581 (2.9); AU5C-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-479 | CONFIRMED | L582 (2.9); AU5C-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-480 | CONFIRMED | L583 (2.9); AU6C-IS-001 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-481 | CONFIRMED | L584 (2.9); AU6C-IS-002 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-482 | CONFIRMED | L585 (2.9); AU6C-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-483 | CONFIRMED | L586 (2.9); AU6C-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-484 | CONFIRMED | L587 (2.9); AU6C-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "configuration", date "not stated" |
| IS-485 | CONFIRMED | L588 (2.9); AU6C-IS-006 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-486 | CONFIRMED | L589 (2.9); AU6C-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-487 | CORRECTED | AC-023. L590 (2.9); AU6C-IS-008 mapped once. date: "not stated" although the file name dates the source (25jul2026), as other rows of the same kind carry |
| IS-488 | CONFIRMED | L591 (2.9); AU6C-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-489 | CORRECTED | AC-020, AC-023. L592 (2.9); AU6C-IS-010 mapped once. quote cut at an escaped pipe (defining row AU6_CHECK L455); its remainder stands in the citing cell; date: "not stated" although the file name dates the source (01aug2026), as other rows of the same kind carry |
| IS-490 | CORRECTED | AC-023. L593 (2.9); AU6C-IS-011 mapped once. date: "24-Jul" is the date of an event the passage counts; the first file is dated 28-Jul-2026 in its name |
| IS-491 | CONFIRMED | L594 (2.9); AU6C-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "25-Jul-2026" |
| IS-492 | CONFIRMED | L595 (2.9); AU6C-IS-013 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "30-Jun-2026" |
| IS-493 | CONFIRMED | L596 (2.9); AU6C-IS-014 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated"; the source cell is the defining row's (AU6_CHECK L459) without its 27-byte machine prefix (F-1, verified: re-inserting it reproduces the stale hash b2024985... in the assembler's working fragment); N-2: IS-172 cites the same record as "algocore_system doc/... (5537631)", open for Claude and Rama (no alignment proposed) |
| IS-494 | CONFIRMED | L597 (2.9); AU6C-IS-015 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-495 | CONFIRMED | L598 (2.9); AU6C-IS-016 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-496 | CONFIRMED | L599 (2.9); AU7C-IS-003 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-497 | CONFIRMED | L600 (2.9); AU7C-IS-004 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "document", date "not stated" |
| IS-498 | CONFIRMED | L601 (2.9); AU7C-IS-005 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-499 | CONFIRMED | L602 (2.9); AU7C-IS-007 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-500 | CONFIRMED | L603 (2.9); AU7C-IS-008 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "code text (comment, docstring or name)", date "not stated" |
| IS-501 | CONFIRMED | L604 (2.9); AU7C-IS-009 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "docstring", date "not stated" |
| IS-502 | CONFIRMED | L605 (2.9); AU7C-IS-011 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "log or alert text", date "not stated" |
| IS-503 | CONFIRMED | L606 (2.9); AU7C-IS-012 mapped once; file:lines, quoted words, label and citing parts and records equal the defining row(s); kind "test (stated expectation)", date "not stated" |
| IS-504 | CORRECTED | AC-020, AC-022, AC-023. L607 (2.9); AU7C-IS-013 mapped once. quote cut at an escaped pipe (defining row AU7_CHECK L289 (raw pipe in the check's own row)); its remainder stands in the citing cell; an approved project record (A01 AUDIT) typed "document" and labelled HISTORICAL (the AU7 check's label), unlike IS-427 and IS-439 ("earlier project record"); date: "not stated" although the file name dates the source (2026-11-05), as other rows of the same kind carry |

G.2 The mapping table (section 6, L689-L1222). 529 local IDs are found in the seven drafts and seven checks (430 writer rows, 99 checker rows); each has exactly one definition row and exactly one mapping row; none is mapped twice and none is missing. IS-001 to IS-504 run without gaps. 20 numbers are shared (IS-001 to IS-020 across parts, IS-411 within AU7: AU7-IS-051 and AU7C-IS-001), each joining rows that cite the same file(s) and the same line list; no two IS rows hold the same passage. Overlapping but different passages stay apart, as the rule says (for example IS-005, OP L2687-2689 and L2697, beside IS-020, OP L2687-2689). The five "retired" entries: AU1C-IS-010, AU2C-IS-011 and AU2C-IS-015 as RESOLUTION 8.6 (RESOLUTION L294-L296) retires them; AU4-IS-069 and AU6-IS-040 are the writers' "not used" rows (AU4 draft L1772, AU6 draft L795), mapped "retired" though the RESOLUTION does not retire them (AUDIT 15.4 row 17, open; section E R-17). The ID-by-ID replacement of step (B) turns ranges of local IDs into IS ranges that denote other sources in 12 AUDIT lines and in section 5: AC-026.

G.3 IC-001 to IC-030 (section 3). Each row names an existing record of the assembled AUDIT with its result (FP-06, FP-18, FP-19, FP-40, FP-20, RQ-01, RQ-05, RQ-12, RQ-15, RQ-21, SB-03, SB-19, SB-27, SB-02, SB-46, XF-09, GT-33, SH-01, SH-02, SH-04, SH-09, SH-11, SH-14, SH-15, SH-16, SH-46, SH-47, LC-05, LC-08, LC-16); each excerpt is text of that record (table rows' cells joined by " / "); every IS number listed is cited by the record (in ten rows the record cites further IS numbers); none chosen. Form of the excerpts and two records missing (SB-18, SH-59): AC-025. The records with "conflict" in other senses (FP-03, GT-48, GT-51, SB-30, SH-31, SH-38, XF-16, XF-20; SB-04 in draft wording only) state no conflict between sources and rightly have no row.

G.4 RS-01 to RS-15 (section 4). The 15 rows are exactly the 15 IS rows whose source or quoted words name Rama (IS-001, IS-014, IS-028, IS-094, IS-113, IS-446 to IS-449, IS-451, IS-452, IS-463, IS-474, IS-476, IS-491); kind, source, date, label and parts equal their IS rows and each quote is a prefix of the IS row's quote. RS-02, RS-09, RS-10 and RS-14 carry the dates of AC-023. The preamble keeps P7-S129, P7-S130 and P7-S132 OPEN FOR RAMA ("nothing here answers them").

G.5 Family coverage (section 5). Ten rows; every part's excerpt is the beginning of that part's family row in the AUDIT's n.1.3 table, and every "Added at the checks" entry equals the last column of that check's section D family table. The AU4 check's family table has no "Sources added" column, so AU4's entries are its "What was found" text, not local IDs (noted; not a finding). The excerpts of AU1, AU2, AU5 and AU7 carry the range artifacts of AC-026.

G.6 The F-1 line. Line 596 is IS-493; its source cell begins "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md". Re-inserting the 27-byte machine prefix at that point (tools/g_f1.py, in memory) gives exactly the old SHA-256 b20249857a322ef05ebcb535fdb639b8e4b734ffd3901d77fb1f1df877f571ba that the assembler's stale fragment ASSEMBLY/tools/frag/sec16.md L24 still shows (N-4, not a finding), so nothing else in the file changed. The file now holds no "/home/" text. The AUDIT's 16.2 row (AUDIT L13246) gives the file's current SHA-256 a802f62d030534563659da706cd7ae48fda222dcba875b146faca79ec126074a, equal to the pinned value.

G.7 N-2 (reported only). IS-172 (AU3-IS-036) cites 02_REPOSITORY_AND_FILE_MAP.md as "algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md ... (5537631)", while IS-493 (AU6C-IS-014) now cites the same record as "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md ..."; the difference is open for Claude and Rama; no alignment is proposed here.

G.8 Totals. 504 rows: CONFIRMED 375, CORRECTED 129 (AC-020: 17 rows; AC-021: 46; AC-022: 42; AC-023: 27; AC-024: 9; a row may name several). Sections 3, 4 and 5 and the mapping table: AC-025, AC-026; F-1 confirmed; N-2 reported.

STATUS: DONE (16-Dec-2026 18:54 IST; 504 rows)
