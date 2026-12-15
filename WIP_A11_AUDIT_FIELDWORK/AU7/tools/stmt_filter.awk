# Prints an evidence file without "Draft wording" blocks; Check/Resolution lines cut to N chars.
BEGIN { skip=0; if (N=="") N=260 }
/^(- P[0-9]-|#|P[0-9]-S)/ { skip=0 }
/Draft wording/ { skip=1 }
skip==1 { next }
/^  (Check|Resolution)/ { print substr($0,1,N) (length($0)>N?" [...]":""); next }
{ print }
