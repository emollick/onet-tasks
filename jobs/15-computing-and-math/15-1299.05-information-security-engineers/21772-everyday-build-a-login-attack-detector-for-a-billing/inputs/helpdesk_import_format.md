# Helpdesk import: security tickets

Owner: Theresa Choi. 5 Oct 2026.

CSV, UTF-8, comma separated, header row, columns in this order. The helpdesk picks up whatever is in the import folder at 02:00. `helpdesk_import_example.csv` has three of the September tickets as I keyed them.

| Column | Rule |
|---|---|
| `external_id` | Up to 64 characters. The import skips an ID it already has, so the same attack or the same break-in must get the same ID if the tool is run again over overlapping days |
| `severity` | `P1`, `P2` or `P3`, see below |
| `category` | `ATTACK` or `TAKEOVER` |
| `district` | District code. `MULTI` if an attack covers more than one |
| `login` | The login, lower case, for a takeover or an attack on one login. Blank otherwise |
| `first_seen` | `YYYY-MM-DD HH:MM`, Central. Takeover: when the attacker signed in |
| `last_seen` | Same format. Takeover: last thing done in that session |
| `sources` | Addresses or ranges, separated by `; `. First 10, then `+N more` |
| `subject` | Up to 80 characters |
| `description` | Up to 1,000 characters, no line breaks. What happened, with the numbers, and what we should do about it. Plain English, we are not engineers |

## One ticket per what

- An attack is one ticket, however long it ran and however many rules it set off.
- Every account somebody got into is its own ticket as well, because I call those customers one at a time.

## Severity

- **P1** Somebody got into an account and changed something: email, mailing address, payment method, autopay or a refund request. Also any staff login they got into.
- **P2** Somebody got into a customer account and changed nothing. Also an attack where they got into at least one account, or an attack aimed at a staff login.
- **P3** Any other attack.

If nothing was found, send the header row on its own so we know the job ran.
