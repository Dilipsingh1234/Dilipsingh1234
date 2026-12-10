# Installation

1. Extract the ZIP. Open a terminal in the extracted `github-profile` folder.
2. For the empty repository shown in your screenshot, run:

```sh
git init -b main
git add README.md assets scripts .github SETUP.md
git commit -m "Create modern GitHub profile"
git remote add origin https://github.com/Dilipsingh1234/Dilipsingh1234.git
git push -u origin main
```

If you already added a README to GitHub, clone that repository first and copy these files into the clone (including the hidden `.github` directory), then commit and push. Do not force push.

3. In GitHub, open Actions → Refresh profile graphics → Run workflow. If Actions are disabled, enable them. If the bot cannot push, check repository Settings → Actions → General → Workflow permissions, and branch protection. The workflow requests contents: write; no personal access token is required for public stats.
4. Replace the LinkedIn search URL with your verified profile URL and the portfolio repository link with your live site URL if desired. Remove the email link if you do not want your address public. Review skills and project descriptions before publishing.
5. The first successful run replaces the initial SVG placeholders. Stats refresh daily; the displayed language mix is based on bytes from public non-fork repositories, not proficiency. Streaks cover the contribution calendar returned by GitHub, not lifetime totals. GitHub can include visible private contribution counts depending on settings. The snake uses GitHub's visible calendar.

## Maintenance
- Edit README.md for content.
- Edit assets/header.svg and assets/typing.svg for visual changes.
- Edit scripts/update_stats.py for metrics.
- The workflow uses the repository's built-in token. For tighter supply-chain controls, pin third-party actions to reviewed full commit SHAs and update them periodically.
- Icons use Shields.io and Skill Icons; these external assets may occasionally be unavailable. Core artwork and generated metrics are local.
- SVG animation support can vary by client; the header and text retain their core message without motion (the typing strip has accessible alt text).

The workflow must be tested on GitHub after upload; local validation does not verify live API permissions or rendering.
