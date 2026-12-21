"""The kind of assignment that is still being filled in: h (demanding) since Dec 12, 1:00 UTC. The site then says "so far" and "not yet". Empty when nothing is."""
GOING = ''
# of 100 professionals, how many would do better, and what else rests on the judges' picture of professionals: not shown since Dec 13, 05:54 UTC. The answers stay in the records. True brings it back in texts and tables; PROS in app.js does so on the page
PROS = False
# attempts that the content filter cut off are made again from the start; until the new one is graded the task stays off the map
# demanding 16332, 16333 (regrade/long, since Dec 12, 13:15 UTC), 11375 and 8966 (regrade/long2, since 17:04 UTC): attempted once more with six hours instead of 70 minutes. Take them out of this list once long_in.py has put the long ones in place (9724 was the first, 16:07 UTC, 16332 the second, 17:34, 8966 the third, 18:28, 16333 the fourth, 22:52)
# demanding 7386 (regrade/long3, since 21:38 UTC): the same
# demanding 14656 (regrade/long8, since 23:48 UTC): the same, because its test databases filled the disk of its own machine
# demanding 8949 (regrade/long5, since 23:50 UTC): the same
HOLD = dict(e=[], h=[])
TEAM_SMALL = 'gdpval look'  # the small stages of the factory that its thread has closed and checked, by name: 'gdpval' (the requests of real professionals) and 'look' (the AI goes over its demanding work once more by itself). Only these show in the findings and on the method page
TEAM_ON = 'eh'; TEAM_GOING = ''  # the kinds of assignment that the map shows for the team of AIs too (h demanding, e everyday), and those that it is still at work on
