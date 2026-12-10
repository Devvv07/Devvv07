<div align="center">

<h3><code>devvv07@github:~$ ./contributions.sh</code></h3>

<img src="./contrib-heatmap.svg" width="860" alt="Animated GitHub contribution heatmap"/>

<br/>

<h3><code>devvv07@github:~$ whoami</code></h3>

<table>
  <tr>
    <td valign="top"><img src="./avi-ascii.svg" width="370" alt="Animated ASCII portrait"/></td>
    <td valign="top"><img src="./info-card.svg" width="490" alt="Developer information card"/></td>
  </tr>
</table>

<sub><code>ACCESS GRANTED // KEEP LEARNING. KEEP BUILDING.</code></sub>

</div>

---

### `devvv07@github:~$ cat README.md`

- 🎓 B.Sc. Data Science — Navrachana University
- 💻 Building with Python, Flask, MySQL, HTML, CSS and JavaScript
- 🧠 Interested in AI, Data Science and Machine Learning
- 🚀 Learning by building real-world projects

---

### Setup notes

1. Replace the sample portrait with your own photo at `assets/source-photo.jpg`.
2. Run `python scripts/prep_photo.py assets/source-photo.jpg`.
3. Run `python scripts/make_ascii_svg.py`.
4. Edit your details in `scripts/make_info_card.py`, then run it.
5. Run `python scripts/fetch_contributions.py` and `python scripts/render_heatmap_svg.py`.
6. Commit and push the generated SVG files to your `devvv07/devvv07` repository.

The daily GitHub Actions workflow refreshes the contribution heatmap. It does not need a personal access token. Contribution fetching can fail if GitHub changes its public HTML, so check the Actions log if an update fails.

> The profile README supports embedded SVG images, but GitHub sanitizes README HTML. Keep animation inside the SVG files; do not put JavaScript in the README.
