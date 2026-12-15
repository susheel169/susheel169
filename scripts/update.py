import json, subprocess, re
from pathlib import Path
repos = json.loads(subprocess.check_output(["gh", "api", "--paginate", "--slurp", "/users/susheel169/repos?per_page=100&type=owner"], text=True))
repos = [r for page in repos for r in page if not r["fork"]]
metrics = f"**{len(repos)}** original public repositories · **{sum(r['stargazers_count'] for r in repos)}** repository stars"
for path in ["assets/snake-dark.svg", "assets/snake-light.svg", "profile-3d-contrib/profile-night-view.svg", "profile-3d-contrib/profile-green.svg"]:
    if not Path(path).is_file(): raise RuntimeError(f"Missing generated graphic: {path}")
block = metrics + """

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
  <img alt="Animated contribution calendar" src="assets/snake-light.svg" width="100%">
</picture>

<details>
<summary>Explore the 3D contribution calendar</summary>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-view.svg">
  <img alt="3D contribution calendar" src="profile-3d-contrib/profile-green.svg" width="100%">
</picture>
</details>
"""
p = Path("README.md")
s = p.read_text()
s, n = re.subn(r"<!-- ACTIVITY_START -->.*?<!-- ACTIVITY_END -->", lambda _: "<!-- ACTIVITY_START -->\n" + block.strip() + "\n<!-- ACTIVITY_END -->", s, flags=re.S)
if n != 1: raise RuntimeError("Activity markers missing or duplicated")
p.write_text(s)
