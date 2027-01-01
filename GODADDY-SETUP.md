# Connect your GoDaddy domain to CG Sudhi (GitHub Pages)

CG Sudhi stays hosted free on GitHub Pages. Your GoDaddy domain is pointed
at it with DNS records — no hosting plan, no file upload to GoDaddy, and
the news pages keep working exactly as they do now.

> **How Arena connects:** Arena has no GoDaddy connector and cannot log in
> to your GoDaddy account. Never share your GoDaddy password, OTP, or API
> keys in chat. Arena prepares the repo side (the `CNAME` file and GitHub
> Pages custom-domain setting); you paste the DNS records below into your
> own GoDaddy dashboard. That is the whole connection.

Current live site: <https://shrknt2580.github.io/sudhi/>

---

## Step 0 — Tell Arena your exact domain

Reply in chat with the domain exactly as bought, for example:

```
cgsudhi.com
```

No `https://`, no `www.`, no trailing slash. Arena will then:

1. Add a file named `CNAME` in the repo root containing only that domain.
2. Merge it to `main` (that is what publishes through GitHub Pages).
3. Set the same domain under GitHub → repo **Settings → Pages → Custom domain**.

Until the domain is known, do **not** create a `CNAME` file with a guessed
or example domain — a wrong `CNAME` breaks the custom-domain check.

## Step 1 — DNS records in GoDaddy

1. Log in at <https://godaddy.com> → **My Products** → your domain → **DNS**.
2. In the DNS records table, **delete or edit** any of these defaults if present:
   - `A` record for `@` pointing to a GoDaddy parking IP (often `92.242…` or `161.35…`)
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

   - `@` means the bare domain, e.g. `cgsudhi.com`.
   - `www` means `www.cgsudhi.com`. GitHub automatically redirects
     `www` ↔ bare domain to whichever one you set as the custom domain.
   - The `AAAA` (IPv6) rows are GitHub's recommended records. If GoDaddy
     rejects an IPv6 value, the four `A` records alone are enough.
   - While first testing you may use TTL `600`; switch back to `3600` after.

5. Save. GoDaddy applies DNS changes immediately on its side, but the rest
   of the internet can take minutes to a few hours to see them.

## Step 2 — Custom domain in GitHub

After the `CNAME` file is on `main`:

1. GitHub repo **shrknt2580/sudhi → Settings → Pages**.
2. Under **Custom domain**, type the same domain and click **Save**.
3. Wait for the DNS check to turn green, then tick **Enforce HTTPS**.
   The certificate is issued/provisioned by GitHub after DNS resolves —
   this can take a while; the site stays live at
   `shrknt2580.github.io/sudhi/` meanwhile.

## Step 3 — Check it works

- Open `https://YOUR-DOMAIN` and `https://www.YOUR-DOMAIN` — both should
  show the CG Sudhi front page (without the `/sudhi/` path; that is the
  normal custom-domain behaviour, all links/CSS are relative so they
  keep working).
- From a terminal (optional):

  ```bash
  dig +short A YOUR-DOMAIN      # expect the four 185.199.108–111.153 IPs
  dig +short CNAME www.YOUR-DOMAIN   # expect shrknt2580.github.io.
  curl -I https://YOUR-DOMAIN   # expect HTTP/2 200 from GitHub Pages
  ```

- AdSense: `ads.txt` is already in the repo root, so it will be served at
  `https://YOUR-DOMAIN/ads.txt`. Add/verify the new domain in your
  AdSense account if it asks for site verification.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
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
