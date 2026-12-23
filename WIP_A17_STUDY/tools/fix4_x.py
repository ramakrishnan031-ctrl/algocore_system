import sys; sys.path.insert(0,'.')
from fixlib import F,ST
f=F(ST); f.sub("read on 23-Dec-2026, are named where a statement uses them; two were read again on 24-Dec-2026.","read on 23 and 24-Dec-2026, are named where a statement uses them."); f.save()
g=F('../ev/A17_SECURITY_CONTROLS_2026-12-23.md')
g.sub("(read on 23-Dec-2026)","(read on 23 and 24-Dec-2026)")
g.sub("- sshd(8): a command sent by a client runs through the user's shell; rsync(1), `--rsync-path`: the program on the other side is looked up in the search path of that shell. Named by the check of 23-Dec-2026 and used in SG-S055.","- sshd(8), login process: \"All commands are run under the user's login shell as specified in the system password database\"; rsync(1), `--rsync-path`: the option names the program to run on the other side, for example when it is not in the default search path of the remote shell. Used in SG-S055.")
g.save()
