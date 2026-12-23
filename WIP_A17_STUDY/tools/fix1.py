import glob
ev="/home/user/a17/study/ev/"
def ed(k,prs):
    f=glob.glob(ev+"A17_"+k+"*.md")[0]; s=open(f,encoding="utf-8").read()
    for a,b in prs:
        assert s.count(a)==1,(k,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,"w",encoding="utf-8").write(s)
ed("DEPEND",[
("Of these the only guide with a list of system packages (`docs/06_deployment_guide.md` L26) names `git`.","Two guides list system packages (`docs/06_deployment_guide.md` L26; `docs/disaster_recovery.md` L192): Python with its environment package, `sqlite3` and, in the first only, `git`; none of the others stands in a list. The tool `sqlite3` is called by the nightly backup lines (`config/cron_registry.yaml` L33, L48; A03, A16), and no installer puts it on the machine."),
("| a search for a Python |\n| PRE | — | `VENV_PY`, `CRON_BLAST_PCT`, `CRON_GUARD_DRYRUN` | HD-S016 to HD-S018 |","| a search for a Python |\n| PRE | — | `VENV_PY`, `CRON_BLAST_PCT`, `CRON_GUARD_DRYRUN` | see HD-S015 |"),
("but only when the committed file equals its source (HD-S024).","but only when the committed file equals its source (HD-S020)."),
("was narrowed to one source instead (UL-S057).","was narrowed to one source instead (UL-S060)."),
("compares the clocks of the PC and the machine before a deploy (HD-S052).","compares the clocks of the PC and the machine before a deploy (HD-S051)."),
("when asked for Indian time (their headers; HD-S052).","when asked for Indian time (their headers; HD-S051)."),
("(A06, A17's firewall rule UL-S036)","(A06; A17's firewall rule, UL-S038)"),
("This is the pattern of the event of 27-Apr-2026 (HD-S030).","This is the pattern of the event of 27-Apr-2026 (HD-S031)."),
])
ed("HOOKS",[
("it runs after the trading day, only reports, and is the only program of the baseline that compares the deployed tree with the commit.","it runs after the trading day and only reports. It is the only program of the baseline that compares the deployed tree with the commit, and it came with `2965667` (03-Aug-2026). By its own text the folder `PROJ` holds no `.git`; the history stays in the bare repository (L1140-1147)."),
("- HD-S025 INTERPRETATION: from the moment","- HD-S028 FACT, a data file that a deploy used to set back: `config/instruments.csv`, written anew on the machine each trading day, was tracked until `2b4d976` (21-Jun-2026); each `checkout -f` brought the committed version back. It is now ignored by git (`.gitignore` L35-39, which names the event). Every other file under `config/` that is tracked and changed on the machine is still set back by the next push.\n- HD-S025 INTERPRETATION: from the moment"),
("HISTORICAL: `docs/audit/integrity_audit_2026.md` L3135-3149 says that no program compares the running folder with the commit, except a search for left-over compiled files.","HISTORICAL: until 03-Aug-2026 no program compared the running folder with the commit, except a search for left-over compiled files (`docs/audit/integrity_audit_2026.md` L3135-3149); the check that came after it (HD-S024) left no result in the repository."),
("the marker file of the alert watcher's degraded state exists (L70-75). Everything else, 0.","the marker file of the alert watcher's degraded state exists (L70-75). Everything else, 0. Without options it takes the main database and the folder `data_store` below the project folder in which the script lies (L84-89)."),
])
ed("UNITS",[
("because the input is empty (L15-20).","because the input is empty (L15-20). Python is started without an option, so its assertions are active."),
("are in neither. A01 C4 records","are in neither. For code 4 the comment names \"manual --resume required\" (L30) and not `deploy/resume.sh`, the way that later runbooks prescribe (A04 TT-19). A01 C4 records"),
])
ed("SECURITY",[
("the mail of the alert watcher comes from that file (A14).","the mail of the alert watcher comes from that file (A14). Its folder is the monitor's own setting `sentinel_dir` (`config/security.yaml` L121; for the gate L155), not `alerts.sentinel_dir` of `config/system_config.yaml` (L381), which the alert watcher reads; both hold the same value (A02 K-20)."),
("State, last-run, key and permission files are each written to a second file and then renamed.","State, last-run, key and permission files are each written to a second file and then renamed, without forcing them to the disk (A03 G-28); no program sets their rights, and no unit sets an umask (UL-S003; A03 G-30)."),
])
ed("SOURCE",[
])
