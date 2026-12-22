# usage: v.sh FILE A,B [width]  masked view of legacy lines
L=/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot
echo "== $1 $2"; sed -n "$2p" "$L/$1" | cut -c1-${3:-260} | sed -E 's#(/home|/opt|/root|/Users)/[^ `"]+#[path]#g; s#[0-9]{1,3}(\.[0-9]{1,3}){3}#[ip]#g; s#\b[A-Z]{2,3}[0-9]{4,6}\b#[acct]#g; s#[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]+#[mail]#g'
