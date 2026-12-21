# Windows laptop deployment

## Infrastructure

The checkout lives at `D:\Projects\Shyama Utsav Hall`. The laptop's existing `Cloudflared` and `wampapache64` Windows services start automatically. The remotely managed `project-kart` tunnel publishes `shyamautsavhall.navdeepraushan.in` through Apache `http://127.0.0.1:80`. The dedicated virtual host proxies to Next.js on `127.0.0.1:3003`. Cloudflare terminates public TLS and the origin remains on loopback. No new firewall exposure is needed. The development port is 3004.

The `ShyamaUtsavHall` user Scheduled Task starts at Windows sign-in, like CineMeet. Failed workers exit through the hidden launcher, allowing Task Scheduler to retry after one minute. Availability depends on the laptop remaining awake with the hosting account signed in.

## Build and deploy a release

Use Node.js 22 or newer. From the checkout, run PowerShell:

```powershell
git pull --ff-only
powershell.exe -NoProfile -ExecutionPolicy Bypass -File deploy\release.ps1
```

The script installs the locked dependencies, runs tests, builds, typechecks, copies the self-contained server to `.runtime/releases/`, then switches the running task to the new release. The current release runs from its own directory while the source checkout builds. The script checks the new HTTP response and attempts to restore the previous release on failure. First use also installs the dedicated task. The build step does not publish application code to GitHub Pages.

Check status and restart an active release:

```powershell
Get-ScheduledTask ShyamaUtsavHall
curl.exe -I http://127.0.0.1:3003/
curl.exe -I https://shyamautsavhall.navdeepraushan.in/
powershell.exe -NoProfile -ExecutionPolicy Bypass -File deploy\release.ps1 -Rollback (Get-Content .runtime\active.txt).Trim()
```

If the task is stopped, use `Start-ScheduledTask -TaskName ShyamaUtsavHall`. To stop cleanly for maintenance, create `.runtime/stop.flag`, wait until the task is no longer Running, and remove the flag before starting it again.

## Apache and Cloudflare

The Apache alias configuration is `C:\wamp64\alias\shyama-utsav-hall.conf`, copied from `deploy/apache/shyama-utsav-hall.conf`. For a future reinstall, copy the alias, validate syntax, then reload Apache from an elevated PowerShell window:

```powershell
Copy-Item deploy\apache\shyama-utsav-hall.conf C:\wamp64\alias\shyama-utsav-hall.conf
$apache = 'C:\wamp64\bin\apache\apache2.4.71\bin\httpd.exe'
& $apache -n wampapache64 -t
# Reload only if syntax is OK.
& $apache -n wampapache64 -k restart
curl.exe -I -H 'Host: shyamautsavhall.navdeepraushan.in' http://127.0.0.1/
```

The authoritative DNS nameservers are `melody.ns.cloudflare.com` and `randy.ns.cloudflare.com`. Hostinger remains the registrar. The migrated DNS record is:

| Type | Name | Target | Proxy | TTL |
| --- | --- | --- | --- | --- |
| CNAME | `shyamautsavhall` | `3b2b60ba-1846-4622-8371-63fe67862766.cfargotunnel.com` | Proxied | Auto (300s) |

The tunnel ingress uses the exact public hostname and service `http://127.0.0.1:80`. Existing tunnel routes and DNS records should be preserved. HTTPS uses the Cloudflare edge certificate. The Cloudflare redirect rule `Shyama Utsav Hall HTTP to HTTPS` upgrades requests for this hostname to HTTPS with status 308, preserving the path and query string. The old DNS record for recovery was a DNS-only CNAME to `buildwithcode915.github.io`, TTL Auto (300s).

The owner requested complete removal of GitHub Pages, including its QR redirect. The Pages workflow has been removed. A repository administrator must unpublish or delete the Pages site in repository settings. This makes the printed github.io QR URL unavailable. The production domain continues through Cloudflare Tunnel to the laptop.

## Environment, logs and backups

There are currently no application secrets. Future runtime secrets belong in the ignored `.runtime/host.env` file, loaded by the hosted Node worker. For development, use an ignored `.env.local`. Never put secrets in `NEXT_PUBLIC_*` variables or commit them. Protect the Windows account and local runtime data.

The launcher writes timestamped stdout and stderr to `.runtime/logs/`. Apache logs are in `C:\wamp64\logs\`. Cloudflare Tunnel status can be checked through its dashboard or NPanel. Inspect the newest app log after a restart.

Release directories under `.runtime/releases/` are kept for immediate rollback. `.runtime/active.txt` identifies the running release. Git and the remote preserve the source, historical static export and everything tracked under `output/`. For recovery on a different computer, back up the runtime releases, `host.env` if created, and any future database/uploads separately to a private backup location. Review old logs/releases periodically once a newer release is verified.

## Rollback

List retained releases and activate a known good one:

```powershell
Get-ChildItem .runtime\releases -Directory
powershell.exe -NoProfile -ExecutionPolicy Bypass -File deploy\release.ps1 -Rollback <release-directory-name>
```

If the tunnel or laptop is unavailable for an extended period, a temporary public-host rollback can restore the source from pre-migration commit `7b62f121d0a249eb73c44ee6625f296dadee0d7a`, publish its static `out/` artifact to Pages, reattach the original custom domain in GitHub Pages, and restore the old DNS record above. Verify Pages' HTTPS certificate and the printed QR URL before switching the record. Keep Pages enabled throughout. When returning to the laptop, repeat the DNS cutover and remove the custom domain from Pages only after the origin and public HTTPS checks pass.
