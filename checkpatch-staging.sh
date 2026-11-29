#!/bin/bash

################################################################################
# Run checkpatch.pl on each sub-directory of drivers/staging in linux kernel.  #
#                                                                              #
# Usage:                                                                       #
#   checkpatch-staging.sh [<top-of-linux-source-tree>]                         #
#                                                                              #
# The source tree can also be given by environment variable TOP_SRC_TREE.      #
# Default: ~/linux                                                             #
################################################################################

set -u

TOP_SRC_TREE="${1:-${TOP_SRC_TREE:-$HOME/linux}}"
STAGING_DIR="$TOP_SRC_TREE/drivers/staging"
SCRIPT_DIR="$TOP_SRC_TREE/scripts"
RESULT_DIR="$TOP_SRC_TREE/checkpatch-staging"

if [ ! -d "$STAGING_DIR" ] || [ ! -x "$SCRIPT_DIR/checkpatch.pl" ]; then
	echo "ERROR: '$TOP_SRC_TREE' is not a linux source tree (no drivers/staging or scripts/checkpatch.pl)!" >&2
	exit 1
fi

# Only remove the result directory of a previous run, never anything else
if [ -d "$RESULT_DIR" ]; then
	rm -rf -- "$RESULT_DIR"
fi
mkdir -p -- "$RESULT_DIR" || exit 1

while IFS= read -r -d '' dir; do
	lastdir="${dir##*/}"
	if [ "$dir" == "$STAGING_DIR" ]; then
		echo "Don't care of files in top directory $dir!"
	else
		echo "Checking $dir > $RESULT_DIR/$lastdir.log"
		find "$dir" -type f -name "*.[hc]" -print0 \
			| xargs -0 -r "$SCRIPT_DIR/checkpatch.pl" -terse -f > "$RESULT_DIR/$lastdir.log"
	fi
	echo
done < <(find "$STAGING_DIR" -maxdepth 1 -type d -print0)
