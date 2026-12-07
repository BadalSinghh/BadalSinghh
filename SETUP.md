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

## Optional contribution snake

The workflow at `.github/workflows/snake.yml` generates the contribution snake and publishes it to the `output` branch.

1. Push the workflow to the default branch.
2. Open **Settings → Actions → General**.
3. Under Workflow permissions, select **Read and write permissions**.
4. Run **Actions → Generate contribution snake → Run workflow** once.
5. When the `output` branch has been created, the contribution snake image in the README should load.

If the workflow cannot push, check Actions permissions and rerun it.

## Third-party stats widgets

The README uses public image endpoints for GitHub stats, language distribution and streaks. These services can occasionally be rate-limited or unavailable. If one stops loading, remove that image or replace its endpoint; the rest of the profile will continue to work.

## Before publishing

- Confirm the OceanEmbed, pipelineguardian and emotion-detection repository URLs are correct and public.
- Remove any technologies you do not currently use.
- Pin your strongest repositories manually on your GitHub profile.
- Review your profile in both dark and light mode. The Observatory artwork is intentionally monochrome and designed primarily for dark mode.
