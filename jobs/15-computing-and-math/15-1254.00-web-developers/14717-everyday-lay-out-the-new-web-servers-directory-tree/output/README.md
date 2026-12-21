# /srv/kag: what goes where

Everything is filed by **year of the sale date, then sale number**. The live and staging sites read the same photos.

| Folder | What goes in it | Who can change it | Who can see it |
|---|---|---|---|
| `media/2026/2612/photos/` | Web-size lot photos, walk-through video | Dana, Jesse | Public |
| `media/2026/2612/catalog/` | Catalog, addenda, price list | Dana, Thuy | Public |
| `media/forms/`, `newsletter/`, `news/2026/`, `press/`, `email/` | Forms, newsletters, news and press pictures, pictures in emails | Dana, Thuy | Public |
| `originals/2026/2612/` | Full-size originals | Dana, Jesse | Thuy can look and copy |
| `drop/` | Unsorted photos for Dana to sort | Dana, Jesse | Nobody else |
| `consignors/C0412/` | Statements and agreements | Linh, Hannah | That consignor, logged in |
| `w9/` | W-9s | Linh, Hannah | Not even the website |
| `archive/` | Old site, database dumps | Marcus | Nobody else |
| `live/`, `staging/` | Site code, cache, thumbnails, logs | Deploy script | Cheyenne, Logan |
| `staging/consignors/` | Made-up papers only | `deploy` login | Staging site |

**Rules**

- Never rename a file once it is in a sale. The lots table looks it up by name.
- No folders inside `photos/`, `catalog/` or a `C####/` folder. The site will not look in them.
- A file named `C####` never goes in `media/`. W-9s go in `w9/`, never in `consignors/`. Linh makes the folder for a new consignor.
- **New sale:** Marcus runs `make_tree.sh --add 2704 2027-04-10` as root. If a date slips into another year, run the same line with the new date and it prints how to move the folder.
- **Can't change a file you should be able to?** Marcus runs `make_tree.sh`. It fixes permissions and deletes nothing.

## Settings for Cheyenne

`DEPLOY_PATH` is `/srv/kag/live/app` or `/srv/kag/staging/app`. Each site's `.env` goes in `shared/` under that.

```
# production
MEDIA_ROOT=/srv/kag/media
PHOTO_PATTERN={year}/{sale}/photos/{file}
SALE_DOC_PATTERN={year}/{sale}/catalog/{file}
CONSIGNOR_ROOT=/srv/kag/consignors
CONSIGNOR_PATTERN={consignor}/{file}
CACHE_DIR=/srv/kag/live/cache
THUMB_DIR=/srv/kag/live/thumbs
SESSION_DIR=/srv/kag/live/sessions
LOG_DIR=/srv/kag/live/logs
```

```
# staging
MEDIA_ROOT=/srv/kag/media
PHOTO_PATTERN={year}/{sale}/photos/{file}
SALE_DOC_PATTERN={year}/{sale}/catalog/{file}
CONSIGNOR_ROOT=/srv/kag/staging/consignors
CONSIGNOR_PATTERN={consignor}/{file}
CACHE_DIR=/srv/kag/staging/cache
THUMB_DIR=/srv/kag/staging/thumbs
SESSION_DIR=/srv/kag/staging/sessions
LOG_DIR=/srv/kag/staging/logs
```

Debian's session clean-up only covers PHP's default folder, so the app has to clear old files from `SESSION_DIR` itself.

## Settings for Marcus

| | Live | Staging |
|---|---|---|
| Document root | `/srv/kag/live/app/current/public` | `/srv/kag/staging/app/current/public` |
| `/media/` | `/srv/kag/media/` | `/srv/kag/media/` |
| `/thumbs/` | `/srv/kag/live/thumbs/` | `/srv/kag/staging/thumbs/` |

- `redirects.conf` goes in the live server block only. Use `location ^~` for `/media/` and `/thumbs/`, so nothing uploaded there can run as PHP.
- `http://` and `kenduskeagauction.com` must redirect to `https://www.` with the path kept. Printed links rely on it.
- The app logs are in `LOG_DIR`, not `/var/log`, and need their own rotation.
