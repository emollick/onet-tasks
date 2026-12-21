# Pipeline sizing notes

Ama Aguilar. Last edit Fri Dec 11, 2026, just before leave. Back February 22.

These are the rules of thumb I use when somebody asks "what box do we need". Nothing here is specific to the harbor matter except the benchmark section.

## What runs on the server

Everything runs on one Windows Server machine: the pipeline, the review web app, Postgres (free, no database license), the search index, and the Lectoris engine. It has never run on Linux. One copy of the pipeline owns a matter, and it does not split a matter across two machines.

Every page goes through `render` (make the image the production order asks for, stamp it later). Pages that need OCR then go through `ocr`. Both stages draw on the same worker pool, so add the hours, don't take the longer one. We render everything that survives the cull, because reviewers look at images. We don't wait to see what is responsive. A slip sheet goes through `render` like any mono page.

## Benchmarks (pipeline_bench_2026-12.csv)

OLDBOX is the server we own. The three LN hosts are Joyce's loaners, which came with 64 GB each. I ran the same page sets on all of them.

- `pages_done / elapsed_s` is for the whole machine at that worker count, not for one worker.
- Runs noted as still in cache read their input from memory. Real jobs don't, so leave those out.
- Going past one worker for each physical core uses hardware threads. It helps a bit. I plan on one worker for each core and treat the rest as gravy.
- The big drawings would not fit at full worker count on the loaners, so those runs stop short. Output falls off with more workers in much the same way for both drawing sizes.
- I had a go with software volume encryption under the scratch volume on LN-24. Those rows are in there too.
- On the last three matters the wall clock got 70% of benchmark speed, running day and night. The rest went on copying in and expanding source media, password files, exceptions, restarts and QC holds. I plan on 70%.

## Memory

- Postgres, the review app and its cache: 64 GB
- Search index: 40 GB
- Windows, antivirus, backup agent: 24 GB
- Each worker: 0.6 GB of its own, plus four page bitmaps held at once (source, deskewed, stamped, encoder). Bitmaps are uncompressed, 4 bytes per pixel, at output resolution and size. I haven't had a job with anything bigger than tabloid until now.

There is one pool, so any mix of pages can be in flight. If it runs out of memory the pool dies and the batch starts again. Don't let it swap.

## Storage

Big array, on spinning disks, which are fast enough for it:

- the source collection as received, all of it, never deleted
- an expanded working copy of the source (containers opened up): 1.25 x the size of the source
- one base image for every page rendered
- production sets: 45% of the base images again for the endorsed copies, plus 10% of the expanded working copy for natives that go out

Average output sizes:

| page | KB |
|---|---|
| mono letter TIFF | 52 |
| color letter JPEG, photos included | 430 |
| 24 x 36 drawing JPEG | 9,600 |
| 36 x 48 drawing JPEG | 19,100 |

Flash, mirrored:

- scratch, 1.4 TB flat. Pages are unpacked here before they are rendered and deleted afterwards
- Postgres and the search index, 36 KB a page together

Text files are small enough to ignore. Keep every volume under 80% full. Everything for a matter stays on line until the matter is closed, all tranches together.

The page file, crash dumps and Windows temp live on the boot volume. Workers do write there when an application opens an attachment.

I'm done with RAID 5 on big disks after last year.

## Setting up and shutting down

- From the day the last box lands I need four full days before a real job: burn-in, keys, array build, install, restore test. Weekends count. Boxes on the 10th means the first job starts at midnight going into the 15th.
- A clean stop takes up to 14 minutes. The pool has to finish its pages and Postgres has to flush. The UPS has to cover that with the server flat out.

## Review stations

The review client is a browser. With our kiosk image nothing is written to the local disk. The kiosk image is Windows 11 only. The review app takes a hardware security key as its second factor and checks it locally, no internet needed. One key a person, and keep one spare.
