#!/bin/sh
# fn.sh nom [max] : la ligne de définition
grep -nE "(function|const|let) $1\b" /home/user/constancy/index.html | cut -c1-${2:-3000}
