**#escrow-release**, Monday, February 16, 2026

**Anna Cooper** 8:41 AM
Need the threat review on DeliveryEscrow 2.3.0-rc2. Deploy is booked for Thursday 2/19, 10 AM. Vikram's on leave until March so this one's yours.

**Anna Cooper** 8:42 AM
What I need to know: what in this release, or in how we hold the keys, can lose a grower's or buyer's money. Code nobody has tested, keys that aren't locked down, all of it. And do we ship Thursday or not.

**Kwame Hudson** 8:47 AM
Folder has the contract, the tests, CI run 1187 with its lcov file, and release.yml. rc2 is frozen, what you see is what would go out. New since 2.2: batch settle, deferred payment, the service fee. Fee starts at 25 bps.

**Ashley Ryan** 8:50 AM
Role dump is from Thursday the 12th, straight off Base. Nobody has touched roles since. Latoya's key register is current as of Friday.

**Anna Cooper** 8:53 AM
Word doc, same layout and severity scale as Vikram's October review (also in the folder). Number them TR-2026-02-01 and up. Close out or carry forward every October item.

**Anna Cooper** 8:54 AM
It goes to Aaron and Angela, so decision on page one in plain words. Angela isn't reading Solidity. Kwame, Jason and Ashley work from the findings, so give them line numbers, the actual fix, an owner and a date.

**Kwame Hudson** 8:55 AM
Don't patch the contract, just tell me what to change and what tests you want. I'll cut rc3.

**Anna Cooper** 8:56 AM
Noon Wednesday please. If anything can't wait for Thursday, put it at the very top.
