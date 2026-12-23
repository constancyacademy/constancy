for i in $(seq 35); do grep -q PRET s1.log && grep -q PRET s2.log && break; sleep 2; done; cat s1.log s2.log
