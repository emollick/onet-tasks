I've built `web11-build.zip`, with the `etc/` folder, `setup.sh` and a two-page Word install sheet. I had no nginx, PHP-FPM or VMware guest here, so **Thursday will be the first time this configuration runs on real nginx**.

**What I tested**
- **Redirects:** I ran all 97 rows of `redirects.csv` through a model of nginx's rules, on all four names over http and https. Each link reaches its new page in one hop. The six removed pages return "gone", after one redirect if they came in on another name.
- **`setup.sh`:** I ran it on a mock web11 with stand-ins for the packages and system services. I made it fail at every system command, then killed it partway 12 times. Each time, running it again finished the job.
- **If nginx rejects a file:** the script stops and says so. The sheet has Terrence take a VM snapshot first. If he has a spare Ubuntu 24.04 machine, a trial run before Thursday is worth it.

**To settle before Thursday** (also on the sheet)
1. **Arjun and Brandon:** do the careers database and mail server accept connections from 10.20.12.41? Nothing in the files says.
2. **Brandon:** can web11 reach the two portal servers and the quote service? The script tests this and reports a failure if not.
3. **Emily:** can the push read careers `storage` on web03? Only the apache account can open it now.

**What will look or work differently**
- VPN staff now reach price books and `/hiring` directly. The closed Lackawanna network no longer does.
- The `/sds` listing keeps full file names but loses the click-to-sort headings.
- Contractors stay on one portal server by the server name at the end of their session ID, as on web03.
- web11 restarts only on Sundays at 3:00 am, and only if an update needs it.

**Worth knowing**
- `setup.sh after-copy` has to run after Friday's push and again after Sunday's. Without it, careers can't save resumes.
- The firewall rules and the `/srv` disk line are in `etc/` as short lists that the script applies, not as whole system files. The accounts and their keys are in `setup.sh`.
- As the build sheet says, everyone with SSH access gets the `adm` group. That lets them, including `deploy`, read the system logs as well as nginx's.
