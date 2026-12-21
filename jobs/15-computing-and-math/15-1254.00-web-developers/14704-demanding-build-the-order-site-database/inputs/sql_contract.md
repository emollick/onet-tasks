# SQL contract for the order site

Adaeze Aguilar, front end. Version 3, November 6, 2026.

The site reads and writes the database only through the files listed here. Each file holds **one SQL statement**. The site reads the file, binds the named parameters and runs it. Table design is yours. These names, parameters and columns are fixed, because the pages are already built on them.

## How the site connects

SQLite 3.45 on the one web server, Python 3.12, standard library `sqlite3`. No extensions and no Python functions registered on the connection.

```python
def connect():
    con = sqlite3.connect("calico.db", timeout=5)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    return con

def run(con, name, **params):
    sql = Path("queries", name + ".sql").read_text()
    with con:
        return con.execute(sql, params).fetchall()
```

## Conventions

- Money is whole cents, as integers.
- Parameters and columns ending in `_local` are the clock time at the venue, `YYYY-MM-DD HH:MM`. I send what the customer typed.
- Parameters and columns ending in `_utc` are UTC. `_utc` parameters come as `YYYY-MM-DD HH:MM:SS`. Columns may be `YYYY-MM-DD HH:MM`.
- `_date` is a Las Vegas calendar date, `YYYY-MM-DD`.
- Order numbers are the number the customer has, with no letter. Customer numbers and venue numbers stay as they are today.
- Status words are `quote`, `hold`, `confirmed`, `out`, `returned`, `cancelled`.
- If a write would promise stock we don't have, the statement must fail. I catch `sqlite3.IntegrityError` and tell the customer. The site does not check first, because two people can be on the same page.

## Reads

| File | Parameters | Columns, in order | Used by |
|---|---|---|---|
| `catalog_availability.sql` | `:venue_id`, `:deliver_local`, `:pickup_local`, `:as_of_utc` | `sku`, `name`, `category`, `kind` (`item` or `kit`), `available`, `rate_cents` | Catalog. One row for every active item and kit, by `sku`. Services are left out. `available` is never below 0. |
| `oversold.sql` | `:as_of_utc` | `sku`, `short_from_utc`, `short_to_utc`, `short_qty`, `order_nos` | James's morning page. From `:as_of_utc` on, one row for each unbroken stretch in which more of an item is promised than we can send. `short_qty` is the worst point in the stretch. `order_nos` is every order with that item off the shelf during the stretch, comma separated. Rental pieces only, not kits. |
| `order_detail.sql` | `:order_no` | `line_id`, `sku`, `name`, `qty`, `rate_cents`, `line_total_cents` | Order page |
| `account_orders.sql` | `:email` | `order_no`, `company`, `status`, `deliver_local`, `pickup_local`, `total_cents` | My Orders. Newest delivery first, every status. |
| `login_lookup.sql` | `:email` | `login_id`, `email`, `password_hash`, `login_state`, `mail_ok` (1 or 0) | Sign-in. One row or none, however the email is capitalized. The site checks passwords with argon2id. `login_state` is `active`, `reset` or `locked`. `reset` sends the person to the page where they set a new password. |
| `open_value_by_month.sql` | `:as_of_utc` | `month` (`YYYY-MM`), `orders`, `total_cents` | Delia's page. Replaces her report 14. |

The catalog runs again every time someone touches a date, so `catalog_availability.sql` has to come back in under 150 ms with all the data loaded.

## Writes

| File | Parameters | What it does |
|---|---|---|
| `create_order.sql` | `:cust_no`, `:venue_id`, `:deliver_local`, `:pickup_local`, `:created_utc` | Starts a `quote` with the next order number. Returns `order_no`. |
| `add_line.sql` | `:order_no`, `:sku`, `:qty` | Adds an item or kit at today's rate. Returns `line_id`. |
| `set_line_qty.sql` | `:line_id`, `:qty` | Changes a quantity. The line keeps its own rate and its total moves in proportion. |
| `change_dates.sql` | `:order_no`, `:deliver_local`, `:pickup_local` | Moves a job. |
| `set_status.sql` | `:order_no`, `:status`, `:hold_until_utc` | Changes status. `:hold_until_utc` is NULL unless the status is `hold`. |
| `log_repair.sql` | `:sku`, `:qty`, `:out_date`, `:back_date` | Takes pieces out for repair. `:back_date` can be NULL. |

Discount, delivery and tax on new orders come from the checkout service later. Leave them at 0 and leave them alone when a line changes.
