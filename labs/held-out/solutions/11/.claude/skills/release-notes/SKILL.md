---
name: release-notes
description: Write the release notes entry for the next Ledgerly version from the commits since the last tag.
disable-model-invocation: true
---
1. Find the last tag with `git describe --tags --abbrev=0`. If there is none, stop and ask.
2. List the commits since that tag. Keep only changes a user of the command line would notice.
3. Write one line per change at the top of CHANGELOG.md, under a heading with the new version.
4. Give money examples in minor units and as printed, like 1250 ($12.50).
5. Show the entry and stop. Don't tag or push: the person who ran this does that.
