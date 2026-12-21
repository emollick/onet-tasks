#!/bin/bash
# photo_copy.sh   called by nightly.sh on BISTPG01, user postgres.
# Writes every new ticket photo to the NAS as an ordinary .jpg named by ticket number:
#    /mnt/nas/photo_archive/2026/09/15/BWD-26-012345_open_8812.jpg
# reads it back, compares fingerprints, and only then records it in dba.photo_archive.
# Nothing here ever deletes from the NAS: Exhibit C-5 needs 36 months.
set -u -o pipefail
NAS=${NAS:-/mnt/nas}; DEST=${DEST:-$NAS/photo_archive}; DB=${DB:-swdprod}
BATCH=${BATCH:-500}
die() { echo "$*" >&2; exit 1; }
# If the NAS is not mounted, /mnt/nas is just an empty folder on the system disk. Do not fill it.
mountpoint -q "$NAS" || die "NAS is not mounted at $NAS"
[ -d "$DEST" ] && [ -w "$DEST" ] || die "$DEST is missing or not writable"
work=$(mktemp -d) || die "no temp space"; trap 'rm -rf "$work"' EXIT
total=0 bad=0 last=0
while :; do
  psql -X -q -d "$DB" -v ON_ERROR_STOP=1 -c "COPY (
     SELECT p.photo_id, to_char(p.stored_at AT TIME ZONE 'America/Chicago', 'YYYY/MM/DD'),
            regexp_replace(t.ticket_no || '_' || p.kind, '[^A-Za-z0-9_-]', '-', 'g') || '_' || p.photo_id || '.jpg',
            encode(sha256(p.jpeg), 'hex'), translate(encode(p.jpeg, 'base64'), E'\n', '')
     FROM ticket_photo p JOIN run_ticket t USING (ticket_id)
     WHERE p.photo_id > $last AND NOT EXISTS (SELECT 1 FROM dba.photo_archive a WHERE a.photo_id = p.photo_id)
     ORDER BY p.photo_id LIMIT $BATCH) TO STDOUT" >"$work/batch" || die "could not read photos from the database"
  [ -s "$work/batch" ] || break
  : >"$work/done"
  while IFS=$'\t' read -r id dir name sha b64; do
    last=$id
    mkdir -p "$DEST/$dir" || die "cannot write to $DEST/$dir"
    if base64 -d <<<"$b64" >"$DEST/$dir/.$name.part" && mv -f "$DEST/$dir/.$name.part" "$DEST/$dir/$name" \
       && [ "$(sha256sum <"$DEST/$dir/$name" | cut -d' ' -f1)" = "$sha" ]; then
      printf '%s\t%s\t%s\n' "$id" "$dir/$name" "$sha" >>"$work/done"; total=$((total+1))
    else bad=$((bad+1)); echo "photo $id did not copy cleanly" >&2; fi
  done <"$work/batch"
  psql -X -q -d "$DB" -v ON_ERROR_STOP=1 <<SQL || die "could not record the copied photos"
CREATE TEMP TABLE c (photo_id bigint, file_path text, sha256 text);
\copy c FROM '$work/done'
INSERT INTO dba.photo_archive (photo_id, ticket_id, ticket_no, kind, taken_at, stored_at, file_path, bytes, sha256)
SELECT p.photo_id, p.ticket_id, t.ticket_no, p.kind, p.taken_at, p.stored_at, c.file_path, octet_length(p.jpeg), c.sha256
FROM c JOIN ticket_photo p USING (photo_id) JOIN run_ticket t USING (ticket_id) ON CONFLICT DO NOTHING;
SQL
done
echo "$total photos copied, $bad failed"
[ "$bad" -eq 0 ]
