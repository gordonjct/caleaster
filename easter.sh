#!/bin/sh
#
# Show both Christian and Orthodox Easter for this year (Default) or a specified year
#
# Requires ncal to work

echo "Christian Easter Sunday: `ncal -e $1`"
echo "Orthodox Easter Sunday:  `ncal -o $1`"

exit 0
