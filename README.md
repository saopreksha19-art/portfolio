# Preksha Sao portfolio

A static site: no build step and nothing to install.

## Run it in VS Code

1. Unzip, then choose **File > Open Folder** and pick `preksha-portfolio`.
2. Open `index.html` in your browser. For automatic reload, install the **Live Server** extension, right-click `index.html` and choose **Open with Live Server**.

## Where things are

| To change | Edit |
|---|---|
| Intro, sidebar, resume, research | `js/app.js`, the `V` object |
| Project names, descriptions, skills, demo links | `js/app.js`, the `P` list |
| Text inside each project page | `js/app.js`, the `MD` object |
| Terminal commands | `js/app.js`, the `CMD` object |
| Colours for light and dark | `css/style.css`, the first two `body` rules |
| Screenshots | `img/` |
| Source files shown in the file browser | `js/data.js`, made by `tools/build_data.py` |

## When you publish code for a project marked "Code not public yet"

1. In `js/app.js`, remove `,off:1` from that project in `P`.
2. In `tools/build_data.py`, add its id and repository name to `M`.
3. Clone all the repos into one folder and run `python tools/build_data.py <folder>`.

## Put it online with GitHub Pages

1. Push these files to a repository, with `index.html` at the top level.
2. On GitHub, open **Settings > Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`.
