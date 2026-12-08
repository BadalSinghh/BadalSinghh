# THE OBSERVATORY — installation and animation notes

## Repository setup

1. Create a **public** repository named exactly `BadalSinghh`.
2. Extract this package.
3. Copy the *contents* of the extracted folder into the root of the cloned repository. Do not copy the outer folder itself.
4. Keep `assets/` and `.github/` as directories at the repository root.
5. Commit and push:

```powershell
git add .
git commit -m "Create The Observatory profile"
git push origin main
```

## Included visual assets

- `assets/observatory-banner.png` — original monochrome eclipse artwork.
- `assets/observatory-orbit.gif` — custom looping orbital animation derived from the artwork.
- `assets/observatory-mark.svg` — orbital insignia.
- `assets/orbit-divider.svg` — orbital divider.

The README uses the animated GIF as its hero. GitHub profile READMEs support embedded images and GIFs, but do not support arbitrary page CSS or JavaScript. The animation is therefore baked into the GIF rather than relying on browser scripts.

## Contribution snake

The workflow at `.github/workflows/snake.yml` generates the contribution snake with `Platane/snk`, post-processes it via `.github/scripts/customize_snake.py` (long 14-segment black serpent, slow ~59s cycle, monochrome Observatory grid), and publishes it to the `output` branch.

1. Push the workflow and script to `main` (updates to `.github/workflows/snake.yml` or `.github/scripts/customize_snake.py` trigger a run automatically).
2. Open **Settings → Actions → General**.
3. Under Workflow permissions, select **Read and write permissions**.
4. You can also trigger **Actions → Generate contribution snake → Run workflow** manually at any time.
5. When the `output` branch has been updated, the contribution snake image in the README will load.

If the workflow cannot push, check Actions permissions and rerun it.

## Third-party stats widgets

The README uses `github-stats-extended.vercel.app` for GitHub stats and language distribution, and `streak-stats.demolab.com` for contribution streaks. These public endpoints can occasionally be rate-limited or unavailable; if one stops loading, swap its endpoint or remove that image and the rest of the profile will continue to work.

## Before publishing

- Confirm the OceanEmbed, pipelineguardian and emotion-detection repository URLs are correct and public.
- Remove any technologies you do not currently use.
- Pin your strongest repositories manually on your GitHub profile.
- Review your profile in both dark and light mode. The Observatory artwork is intentionally monochrome and designed primarily for dark mode.
