# Connect cgsudhi.in (GoDaddy) to CG Sudhi (GitHub Pages)

CG Sudhi stays hosted free on GitHub Pages. Your GoDaddy domain
**`cgsudhi.in`** is pointed at it with DNS records — no hosting plan, no
file upload to GoDaddy, and the news pages keep working exactly as they
do now.

> **How Arena connects:** Arena has no GoDaddy connector and cannot log in
> to your GoDaddy account. Never share your GoDaddy password, OTP, or API
> keys in chat. Arena prepares the repo side (the `CNAME` file, rebuilt
> pages with canonical links, and the GitHub Pages custom-domain
> setting); you paste the DNS records below into your own GoDaddy
> dashboard. That is the whole connection.

**Status**

- [x] Domain confirmed: `cgsudhi.in`
- [x] Repo `CNAME` file added (`cgsudhi.in`), pages rebuilt with
      `https://cgsudhi.in/…` canonical links (`build.py` reads `CNAME`)
- [x] Merged to `main` — GitHub Pages publishes from `main`
- [x] GitHub Pages custom domain set to `cgsudhi.in`
- [ ] **GoDaddy DNS records added (your step — see below)**
- [ ] DNS propagates → GitHub verifies → enable **Enforce HTTPS**

Current live site (until DNS below is added):
<https://shrknt2580.github.io/sudhi/> — `cgsudhi.in` may still show the
GoDaddy parking page until Step 1 is done. At last check it resolved to
GoDaddy parking IPs `13.248.243.5` / `76.223.105.230`.

---

## Step 1 — DNS records in GoDaddy (do this now)

1. Log in at <https://godaddy.com> → **My Products** → **cgsudhi.in** → **DNS**.
2. In the DNS records table, **delete or edit** any of these defaults if present:
   - `A` record for `@` pointing to a GoDaddy parking IP
     (`13.248.243.5`, `76.223.105.230` — the parking IPs actually seen
     for `cgsudhi.in` — or `92.242…`, `161.35…`). **All four GitHub `A`
     records below must replace these; the `AAAA` records alone are not
     enough.** If GoDaddy won't let you add a second `A @`, edit an
     existing parking row and change its value instead.
   - `AAAA` record for `@` pointing to GoDaddy parking
   - `CNAME` record for `www` pointing anywhere except the value below
   - any **URL Forwarding** for `@` or `www` (GoDaddy → Forwarding section)
3. **Keep** your `MX`, `TXT`, `NS`, and `CNAME` for services like
   Google Workspace / Microsoft 365 email — only change the records below.
4. Click **Add** and create exactly these records:

   | Type   | Name | Value                              | TTL   |
   | ------ | ---- | ---------------------------------- | ----- |
   | `A`    | `@`  | `185.199.108.153`                  | 3600  |
   | `A`    | `@`  | `185.199.109.153`                  | 3600  |
   | `A`    | `@`  | `185.199.110.153`                  | 3600  |
   | `A`    | `@`  | `185.199.111.153`                  | 3600  |
   | `AAAA` | `@`  | `2606:50c0:8000::153`              | 3600  |
   | `AAAA` | `@`  | `2606:50c0:8001::153`              | 3600  |
   | `AAAA` | `@`  | `2606:50c0:8002::153`              | 3600  |
   | `AAAA` | `@`  | `2606:50c0:8003::153`              | 3600  |
   | `CNAME`| `www`| `shrknt2580.github.io`             | 3600  |

   - `@` means the bare domain `cgsudhi.in`; `www` means `www.cgsudhi.in`.
     GitHub automatically redirects `www` ↔ bare domain.
   - The `AAAA` (IPv6) rows are GitHub's recommended records. If GoDaddy
     rejects an IPv6 value, the four `A` records alone are enough.
   - While first testing you may use TTL `600`; switch back to `3600` after.

5. Save. GoDaddy applies DNS changes immediately on its side, but the rest
   of the internet can take minutes to a few hours to see them.

## Step 2 — Custom domain in GitHub (done by Arena)

GitHub repo **shrknt2580/sudhi → Settings → Pages → Custom domain** is set
to `cgsudhi.in` (same value as the repo `CNAME` file). After the DNS
records above resolve, GitHub's check turns green and the HTTPS
certificate is provisioned automatically — then tick **Enforce HTTPS**
in the same Settings → Pages screen. (Arena's GitHub token cannot change
Pages settings via the API — it returns 403/404 — so this checkbox must
be ticked by the repo owner in the UI.)

GitHub may also require an ownership challenge before it verifies the
domain (Pages API: `protected_domain_state: unverified`). GitHub shows
steps like: create a TXT record for
`_github-pages-challenge-shrknt2580.cgsudhi.in` with a given code value.
In GoDaddy DNS add it as:

| Type | Name (GoDaddy field) | Value | TTL |
| ---- | -------------------- | ----- | --- |
| TXT  | `_github-pages-challenge-shrknt2580` | *(code shown by GitHub)* | 3600 |

Use only that left-most label in GoDaddy's Name field — **not** the full
`_github-pages-challenge-shrknt2580.cgsudhi.in`, or GoDaddy creates
`…cgsudhi.in.cgsudhi.in`. Copy the code exactly. The code is the public
DNS value GitHub asks for (not a password). Keep the record until
GitHub shows the domain verified (keeping it afterwards is harmless).
GitHub usually verifies within minutes of the TXT appearing, although
its message warns propagation can take up to 24 hours. Only after
verification + certificate provisioning does `https://cgsudhi.in` stop
showing a certificate warning; tick **Enforce HTTPS** then.

## Step 3 — Check it works

- Open <https://cgsudhi.in> and <https://www.cgsudhi.in> — both should
  show the CG Sudhi front page (without the `/sudhi/` path; that is the
  normal custom-domain behaviour, all links/CSS are relative so they
  keep working).
- From a terminal (optional):

  ```bash
  dig +short A cgsudhi.in            # expect the four 185.199.108–111.153 IPs
  dig +short CNAME www.cgsudhi.in    # expect shrknt2580.github.io.
  curl -I https://cgsudhi.in         # expect HTTP/2 200 from GitHub Pages
  ```

- AdSense: `ads.txt` is already in the repo root, so it will be served at
  `https://cgsudhi.in/ads.txt`. Add/verify `cgsudhi.in` in your AdSense
  account if it asks for site verification.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Browser: "Your connection is not private" for `https://cgsudhi.in` | The parking IPv4 `A @` records (`13.248.243.5` / `76.223.105.230`) are still present — browsers are reaching GoDaddy's parking server, whose certificate doesn't match `cgsudhi.in`, and GitHub keeps the domain *unverified* (no certificate issued) until the `A` records point to GitHub. This is not a hack/virus and "Proceed anyway" is not the fix. Delete the parking `A @` rows, add all four GitHub `A` rows, set `www` `CNAME` to `shrknt2580.github.io`, wait for propagation + GitHub's DNS check to turn green, then enable **Enforce HTTPS**. Test over `http://` first; the `https://` warning clears only after GitHub provisions the certificate (minutes to hours after DNS is correct). |
| GoDaddy parking page still shows | A default parking `A @`, `AAAA @`, or URL Forwarding was left in place — delete it (Step 1.2) and wait for propagation. |
| `www` shows an error, bare domain works | The `www` `CNAME` must be exactly `shrknt2580.github.io` (no `https://`, no `/sudhi`). |
| GitHub says "domain is not properly configured" | DNS hasn't propagated yet, or a record above is missing/wrong type. Re-check the table, then wait and re-save in Settings → Pages. |
| HTTPS / certificate warning | Wait for GitHub to provision the certificate after DNS resolves, then enable **Enforce HTTPS**. Don't force it early. |
| Email stopped working | An `MX`/`TXT` record was deleted by mistake. Restore it from GoDaddy's DNS history — the records in Step 1 never touch mail records. |
| Site loads but old `github.io/sudhi/` links | Normal — GitHub redirects the old URL to the custom domain once it is verified. |

## Going back

To undo: remove the records in Step 1, delete the domain in
**Settings → Pages**, and delete the repo's `CNAME` file. The site
returns to `shrknt2580.github.io/sudhi/`.
