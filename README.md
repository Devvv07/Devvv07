```html
<div align="center">

<h3><code>devvv07@github:~$ ./contributions.sh</code></h3>

<img src="./contrib-heatmap.svg" width="100%" alt="GitHub Contribution Heatmap"/>

<br/>

<h3><code>devvv07@github:~$ whoami</code></h3>

<table>
  <tr>
    <td align="center" valign="middle">
      <img src="./avi-ascii.svg" width="370" alt="Animated ASCII Portrait"/>
    </td>
    <td align="center" valign="middle">
      <img src="./info-card.svg" width="490" alt="Developer Information Card"/>
    </td>
  </tr>
</table>

<br/>

<sub><code>ACCESS GRANTED // KEEP LEARNING. KEEP BUILDING.</code></sub>

</div>

---

### `devvv07@github:~$ cat README.md`

- 🎓 B.Sc. Data Science Student at Navrachana University
- 💻 Working with Python, Flask, MySQL, HTML, CSS and JavaScript
- 🧠 Interested in Artificial Intelligence, Data Science and Machine Learning
- 🚀 Learning by building real-world projects
- ⚡ Exploring new technologies and improving my problem-solving skills

---

### `devvv07@github:~$ ls projects/`

- **Nuv Developer** — An educational platform built using Flask and MySQL.
- **DermaScan AI** — An AI-based skin disease detection project.
- **Navrachana Canteen System** — A desktop-based canteen ordering application.

---

### `devvv07@github:~$ setup.sh`

Want to customize this profile? Follow these steps:

**1. Install the required dependencies**

```bash
python -m pip install -r scripts/requirements.txt
```

**2. Add your portrait**

Place your photo inside the assets folder:

`assets/source-photo.jpg`

**3. Prepare your portrait**

```bash
python scripts/prep_photo.py assets/source-photo.jpg
```

**4. Generate the ASCII portrait**

```bash
python scripts/make_ascii_svg.py
```

This generates `avi-ascii.svg`.

**5. Customize your information card**

Edit your details in:

`scripts/make_info_card.py`

Then run:

```bash
python scripts/make_info_card.py
```

**6. Fetch GitHub contribution data**

```bash
python scripts/fetch_contributions.py
```

**7. Generate the contribution heatmap**

```bash
python scripts/render_heatmap_svg.py
```

**8. Upload the generated SVG files**

Commit and push the generated files to your GitHub repository.

---

### `devvv07@github:~$ automation.log`

- GitHub Actions can automatically refresh the contribution heatmap through a scheduled workflow.
- No personal access token is required by the public contribution data workflow.
- If contribution fetching fails, check the GitHub Actions logs.
- GitHub may change its public contribution page, which can occasionally affect data fetching.
- Scheduled workflow execution depends on the configured cron schedule.

---

<div align="center">

<sub><code>END OF FILE // BUILT WITH CURIOSITY AND CODE.</code></sub>

<br/>

<sub>© 2026 Devvv07 | Keep Learning. Keep Building.</sub>

</div>
```
