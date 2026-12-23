#!/bin/bash
# run.sh DATE OUTDIR [RECS]
cd /home/user/a16_work/sheet && python3 -I -B -c "import runpy,sys; sys.path.insert(0,'/home/user/a16_work/sheet'); sys.argv=['build.py']+sys.argv[1:]; runpy.run_path('/home/user/a16_work/sheet/build.py',run_name='__main__')" "$@"
