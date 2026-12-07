# The Observatory — setup

## 1. Create the profile repository

Create a **public** repository named exactly:

`BadalSinghh`

The repository name must match your GitHub username. Initialize it with a README only if you plan to replace that README with the one in this package.

## 2. Add the files

Copy the contents of this package into the root of that repository:

- `README.md`
- `assets/observatory-banner.png`
- `assets/observatory-mark.svg`
- `assets/orbit-divider.svg`
- `.github/workflows/snake.yml` (optional)

Keep the directory names unchanged because the README uses relative asset paths.

## 3. Check repository links

The README currently points to:

- `BadalSinghh/OceanEmbed`
- `BadalSinghh/pipelineguardian`
- `BadalSinghh/emotion-detection`

Confirm each repository slug is still correct and public. If a project uses a different repository name, edit its link in `README.md`.

ModelLab is described as an idea in development and intentionally has no repository link.

## 4. Enable the contribution snake (optional)

The included workflow generates the snake SVG and publishes it to a branch named `output`.

1. Push `.github/workflows/snake.yml` to the profile repository's default branch.
2. Open **Settings → Actions → General**.
3. Under Workflow permissions, allow **Read and write permissions**.
4. Open **Actions → Generate contribution snake → Run workflow**.
5. After it succeeds, add this snippet to the README where you want the animation:

   ```html
   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/BadalSinghh/BadalSinghh/output/github-contribution-grid-snake-dark.svg" />
     <img alt="GitHub contribution graph snake animation" src="https://raw.githubusercontent.com/BadalSinghh/BadalSinghh/output/github-contribution-grid-snake.svg" />
   </picture>
   ```

The workflow runs daily after that. If GitHub blocks the workflow from pushing, check the repository's Actions permissions and rerun it.

## 5. Preview before publishing

GitHub README rendering is not identical to a normal website. Check the profile page after pushing and adjust spacing if needed. GitHub strips some HTML/CSS, so this design intentionally uses supported Markdown, basic HTML, tables and repository-relative images.

## 6. Personalize

Before publishing, verify the project summaries and technology lists. Remove anything you no longer use. Add only contact links you want public.
