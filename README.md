# Preksha Sao | Portfolio

I work with data, machine learning and AI to build practical solutions to real-world problems. This is my portfolio, built to look and feel like a GitHub profile, with a few surprises hidden inside.

I'm an M.Tech Data Science student at Delhi Technological University, and I'm open to Data Science and AI/ML Engineering opportunities.

**Contact:** saopreksha19@gmail.com · [LinkedIn](https://www.linkedin.com/in/prekshasao/) · [GitHub](https://github.com/saopreksha19-art) · [Portfolio](https://portfolio.saopreksha19.workers.dev)

---

## What's inside

Eight projects, each with its own page:

| Project | What it does | Stack |
|---|---|---|
| **Retail demand forecasting** | Forecasts product demand from M5 retail sales and turns each forecast into a reorder recommendation. 23.86% lower validation MAE than a 7-day naive forecast. | Python, SQL, XGBoost, Streamlit |
| **Research paper assistant** | Answers questions across PDFs and cites the source document and page. | LangChain, ChromaDB, Hugging Face, Llama, Streamlit |
| **Deep learning time series** | LSTM and GRU networks that predict 7 days of sales from the previous 28. The GRU is 16.3% better than a seasonal naive forecast. | TensorFlow, Pandas, Streamlit |
| **Loan risk analysis** | Finds where 1.3 million Lending Club loans go bad, by grade, purpose, term and debt-to-income ratio. | SQL, Python, Tableau |
| **Driver drowsiness detection** | Watches a driver's eyes through the webcam and sounds an alarm after 1.5 seconds of closure. | TensorFlow, OpenCV, Streamlit |
| **Multi-threaded file search** | A C++17 search engine with its own thread pool, inverted index and query parser. 42 tests. | C++, CMake |
| **Real-time transaction analytics** | Streams simulated transactions and flags unusual behaviour. | Kafka, PySpark, PostgreSQL, Streamlit |
| **Snake game** | A C++17 desktop game, with a playable browser version on its page. | C++, SDL2, CMake |

There's also a page on my research: the **calibration and reliability of Graph Neural Networks** under class imbalance and structural heterogeneity. It asks whether a model that says "90% sure" is actually right nine times out of ten when one class is rare. This work is in progress.

## Things to try on the site

- **Ask my terminal.** Type `help` to see the commands. `whoami`, `ls`, `skills`, `demos` and `contact` are a good start. There may be a secret command too.
- **Reorder calculator.** On the retail forecasting page, drag the sliders and watch the reorder point change, using the same formula as the project's inventory code.
- **Search engine demo.** On the file search page, run real queries such as `thread OR mutex`, `"thread pool"` or `search -mutex` against the project's sample documents.
- **Snake.** Play it in the browser with arrow keys, WASD or swipes.
- **Role toggle.** Pick "Data Scientist" or "AI/ML Engineer" on the home page and the pinned projects reorder to match.
- **Skills grid.** Click a square or a skill name to see which projects use it. Or press "Release the snake" and watch.
- **Command palette.** Press `/` or `Ctrl/Cmd + K` to jump to any page, project, skill or source file.
- **Light and dark theme.** It follows your system until you pick one.

## How it's built

The whole site is plain HTML, CSS and JavaScript, with no framework and no build step.

- `app.js` holds the pages, the router, the terminal, the demos and the command palette. Pages are switched with the URL hash (`#retail`, `#resume` and so on), so every project has a shareable link.
- Project source files are embedded as data, so the built-in file browser shows real code with syntax highlighting without calling any API.
- The search engine demo is a JavaScript port of the C++ tokenizer, index and query parser.
- Animations respect `prefers-reduced-motion`.

`app.js` expects the page shell to provide the elements it hooks into (`#app`, `#crumb`, `#th`, `#pal`, `#pq`, `#hits`, `#open`, `#toast`), the `REPOS` data object, and the theme helpers (`theme`, `applyTheme`, `savedTheme`, `defaultTheme`). Screenshots are loaded from `img/` as `.webp` files.

## Run it locally

Open the site's `index.html` in a browser, or serve the folder with any static server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Editing the content

- **Add or change a project:** edit the `P` array near the top of `app.js`, add its page content to the `MD` object, and add its repository data to `REPOS`.
- **Change the skills list:** edit the `SK` array. The skills grid and the filters update on their own.
- **Change the intro text:** the sidebar and README text are in `overview()`, the terminal's `whoami` is in `CMD`, and the greeting is in `home()`.

---

Thanks for stopping by. If something here caught your eye, say hello.
