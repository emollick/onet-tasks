Settlement files - Washita Basin Miners Cooperative
Noah Guzman, updated April 2, 2026

Everything sits in one folder on the office server (Ubuntu 24.04, Python
3.12, nothing else installed). Python finds its data next to settle.py.

FILES

settle.py                 the monthly settlement. Ronald Phillips wrote it,
                          I changed the output to JSON last fall.
roster.json               members, hosts and sites. I keep one copy and edit
                          it as things change. "from" and "to" on a site are
                          dates; "to" is the date the next holder starts.
                          nameplate_ths is the total for the site in TH/s.
                          host_pct is a percentage.
shares.csv                out of the stratum server. One row per site per
                          hour. "hour" is the start of the hour on the
                          server's clock, which is set to Central.
                          "accepted" is the number of accepted shares,
                          "diff_sum" is the sum of their difficulty, as the
                          stratum server assigned it. No row means the site
                          sent nothing that hour. The Scrypt port went live
                          on March 2. It has one share log, both coins.
node_export.json          blocks our pool found, plus the height of each
                          chain at the top of every hour. From our own
                          bitcoind, litecoind and dogecoind. Times are UTC.
                          "difficulty" is what the node gives for the block.
                          "reward" is the coinbase output total in base
                          units. "confirmations" is from the moment of the
                          export, -1 means the block is not on the chain.
                          "auxpow_parent" is the hash of the parent header.
settlement_YYYY-MM.json   one per closed month. Each month opens from the
                          one before. Amounts are in base units. Gloria
                          imports "payouts" to the wallet and sends whatever
                          is marked PAY.

WHO ELSE USES IT

portal_export.py          belongs to Kavita Patterson at Sandstone Web, who
                          run the member portal. Their server has a copy of
                          this folder and runs it every night for the latest
                          month. They install their own copy, so an edit
                          here goes nowhere. The portal shows Bitcoin only.
                          Their contract has no changes in it until July.
fee_scenarios.py          belongs to Gary Willis. He runs it himself before
                          board meetings.
cron on the office server runs "python3 settle.py YYYY-MM --write" on the 2nd.
                          Exit code 0 is good, 3 means no block was credited,
                          anything else emails me. It then reads the line
                          that starts with TOTAL PAID and posts that figure
                          to the Bitcoin clearing account. I have turned it
                          off until the new code is in.
