# Client portal: system notes

Maintained by K. Wilson. Last updated 2026-05-01.

## What it is

portal.rosalindavereporting.com. Attorneys, paralegals and insurers log in to
schedule jobs, see invoices and download transcripts, exhibits and synced
deposition video. About 340 active client log-ins across 61 accounts.

## Server (Gulfline Hosting, Tampa, plan MV-8, $214/month)

- 8 vCPU, 32 GB RAM, Ubuntu 22.04 LTS
- 120 GB system disk, 41 GB used (OS, code, database, logs)
- 5,000 GB data disk mounted at /srv/files, 89% used at the end of April. MV-8 disks can't
  be extended.
- Outbound speed test 2026-04-22, from the server to a test host in Virginia:
  310 Mbps sustained over 20 minutes
- 10 TB/month outbound included, never close

## Software

- nginx 1.24, PHP 8.2-FPM, Laravel 11, MariaDB 10.11, Redis (sessions, queue)
- `league/flysystem-aws-s3-v3` is not installed. Only the local disk driver is used.

## How files get in

1. Pedro and David SFTP to /srv/files/incoming.
2. `php artisan ingest:scan` runs every 10 minutes: matches the job number,
   writes the SHA-256 to `files`, moves the file to /srv/files/{year}/{job_no}/.
3. Clients are emailed that the file is ready.

Largest file to date: 26-0059_Vance_V1_sync.mp4, 11.9 GB.

## How files get out

`DownloadController@show` checks that the user is a party on the job, then
streams the file through PHP:

```php
return response()->stream(function () use ($path) {
    $fh = fopen($path, 'rb');
    while (!feof($fh)) {
        echo fread($fh, 1048576);
        flush();
    }
    fclose($fh);
}, 200, [
    'Content-Type'        => $file->mime,
    'Content-Length'      => $file->size_bytes,
    'Content-Disposition' => 'attachment; filename="'.$file->name.'"',
]);
```

No Range support, so nothing resumes and the in-page video player can't seek.

Relevant settings:

```
# /etc/php/8.2/fpm/pool.d/portal.conf
pm = static
pm.max_children = 24
request_terminate_timeout = 3600

# /etc/nginx/sites-enabled/portal.conf
location ~ \.php$ {
    fastcgi_pass unix:/run/php/portal.sock;
    fastcgi_buffering off;
    fastcgi_read_timeout 3600;
}
```

The same 24 workers serve the rest of the portal.

## Other code that touches files

| Where | What it does |
|---|---|
| `DownloadController` | single-file download |
| `PlayerController` | in-page video preview (HTML5 `<video>`), same stream code |
| `TranscriptViewer.vue` | PDF.js viewer, fetches the PDF by XHR |
| `ExhibitZipJob` | builds the per-job exhibits zip on first request, saves it beside the originals |
| `ingest:scan` | see above |

All of them use absolute paths under /srv/files. `files.path` in the database
holds the path relative to /srv/files.

## Download record

Every download writes `download_log` (user_id, file_id, started_at, ip) when the
check passes. It does not record whether the file arrived. The nginx access log
has bytes sent; kept 45 days, then rotated off. I join the two for the monthly export.
`download_log` has never been pruned.

## Second copy

Nightly rsync at 01:30 to the NAS in the Orlando office (6 TB usable, encrypted
volume). One copy, no versions.

## Known problems

- Long video downloads stop part way. Client has to start again from zero.
- On 2026-03-19, 10:40 to 11:25, log-in and scheduling timed out for everyone. All 24
  PHP workers were busy; 21 of them were sending video.
- Data disk space.
