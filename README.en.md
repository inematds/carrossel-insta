# carrossel-insta

[![Carrossel Insta](guia/assets/banner-en.jpg)](https://inematds.github.io/carrossel-insta/guia/en/)

[Guide](https://inematds.github.io/carrossel-insta/guia/en/) · [English](README.en.md) · [Español](README.es.md) · [Playbook](PLAYBOOK.md)

## What it is

**You want to explain a hard idea and keep readers with you to the end.** Carrossel Insta is a free kit that runs on your computer and helps with four things.

- **The topic.** Give it five scores and the kit tells you whether it's worth turning into slides.
- **The slides.** Build 2 to 10, each with a title at the top, an image in the middle, and text at the bottom.
- **The files.** Get the same sequence as images for social media, a PDF, and a page for your website.
- **The results.** Record your post's numbers after 24 hours and 7 days, then compare them.

You provide the images and text. The kit builds the slides, saves the approved version, and organizes the files. You publish the result.

🎬 Video: in production; it goes into the [guide](https://inematds.github.io/carrossel-insta/guia/en/#video) once published.

## How much it costs

The guide and the kit are free, and building the slides has no usage fees. If you want AI help, you use the Claude Code or Codex subscription you already have. To post on social media, you need a Metricool account: check the price on the official website.

- **🧠 AI:** Suggests three topics with sources and scores and can run the commands for you. Uses your plan's limit. You can do this part by hand.
- **⚙️ Software, no AI:** Adds up the scores, builds the slides, PDF, and page, records the approval, prepares the package, and saves the results. Runs on your computer without using AI.
- **🔌 External service:** The kit doesn't call any API. You use Metricool yourself, on its website, only for social media. Check the price on the official website.

## What’s in the kit

This kit helps you turn a hard idea into a clear carousel with your own images and text, ready to share on social media, as a PDF, or on your website. Here’s what you get:

**What the program does**

- **[Topic scoring](motor.py)**: adds up the five scores you give the topic and tells you whether it's worth turning into slides.
- **[Slide builder](motor.py)**: builds 2 to 10 slides with a title at the top, an image in the middle, and text at the bottom, and lets you know if the text doesn't fit.
- **[Ready-to-use files](motor.py)**: creates images for social media, a PDF, a page for your website, and a preview with every slide side by side.
- **[Version approval](motor.py)**: records who approved the version and blocks creation of the social media draft package if that version changes after approval.
- **[Metricool draft package](motor.py)**: bundles the images in order and the caption with web addresses removed into a ZIP file you can open to create a draft in Planner.
- **[Results history](motor.py)**: saves the post link and the numbers you record after 24 hours and again after 7 days, then compares results by format and platform.

**What's included**

- **[Sample outline](exemplos/roteiro.json)**: shows how to lay out the topic, caption, and slides so you can copy the outline and fill it in with your own content.
- **[Three sample images](exemplos)**: illustrate the sample outline so you can test the slide builder before using your own images.
- **[Playbook (in Portuguese)](PLAYBOOK.md)**: walks you through your first test starting from an empty folder and shows you how to measure results and improve future posts.
- **[Ready-to-use prompt for your AI assistant (in Portuguese)](PLAYBOOK.md)**: asks for three carousel ideas with sources and scores, and tells your AI assistant to build only the one you approve.
- **[Automated tests](tests/test_motor.py)**: check that the slide builder, version approval, draft package, and results history work on your computer.

## Technical setup

Install Python 3.10+, Pillow, and the DejaVu Sans and DejaVu Sans Bold fonts. On Debian or Ubuntu, the `fonts-dejavu-core` package provides the fonts. On other systems, install the DejaVu fonts and check that Pillow can find them by name.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python motor.py montar exemplos/roteiro.json saida/demo --demonstracao
```

Open `saida/demo/previa.jpg` to review the sequence, `saida/demo/index.html` to browse the slides, and `saida/demo/carrossel.pdf` to view the document. The example is fictional and cannot be exported for publication.

## The process from start to finish

| Step | Command / input | Who |
|---|---|---|
| Choose | Copy `exemplos/roteiro.json` and the images to a folder of your own. Fill in the topic, why people would share it, the caption, and the sources. `python motor.py avaliar ROTEIRO` adds up the ratings on a scale from 1 to 5. | Editor or agent using a subscription |
| Build | `python motor.py montar ROTEIRO SAIDA` builds 2 to 10 slides when the topic scores at least 19/25 overall and at least 3/5 for relevance. | Engine |
| Review | Open the preview and read the caption. `python motor.py aprovar SAIDA --responsavel NOME` records the version. To make changes, build the carousel in a different folder and approve the new version. | Editor |
| Export | `python motor.py metricool SAIDA entrega.zip --conta MARCA --rede instagram` generates ordered PNGs, a caption without URLs, and a draft manifest. Extract the ZIP and open a draft in the specified brand's Planner. | Engine and editor |
| Record | `python motor.py registrar SAIDA --link URL --banco historico.sqlite` stores the link to the live post. Add `--rede` for another destination. | Editor |
| Learn | `python motor.py medir ID 24h 1000 30 22 --banco historico.sqlite` takes reach, shares, and saves in that order. Repeat for `7d` and run `python motor.py resumo --banco historico.sqlite` to compare formats by social network and time window. | Editor and engine |

The ZIP **is not a format that Metricool imports automatically**. Open it and follow the order in the manifest when working in the Planner. The engine associates the post with an ID per network in the history. Rerunning the command with the same link and version leaves the record unchanged. The data in the example commands is for illustration.

When hosting the HTML, upload the `visual/` folder as well. The PDF is a paginated document in portrait orientation. Check the destination before publishing and adjust the aspect ratio if the channel requires it. The format selector qualifies the script and its metrics. All formats share the requested layout.

## Where to use it

- Instagram, Facebook, or TikTok, depending on whether the account supports photo posts in the Planner.
- LinkedIn, as a PDF document to teach a process or summarize a case.
- A website or help center, as an HTML sequence.
- A class, workshop, or onboarding session, as supporting material in PDF or HTML.
- A product catalog or comparison, with one image and one explanation per item.

## Verification

```sh
python -m unittest discover -s tests -v
```

The test uses local files and URLs reserved for examples. It covers the outputs, the restriction on exporting the demo for publication, approval, the package, invalidation after changes, and the history. The operator completes the external step in the Planner.

## Roadmap

1. A verifiable topic proposal and review, with a source and a decision on whether to produce it.
2. A Metricool draft package and reuse of the same script in PDF and HTML.
3. A history of results to test one editorial hypothesis per round.
4. If you need integrated scheduling, implement an adapter only after validating the brand, media, status, and deduplication in a test account. Start with the [playbook](PLAYBOOK.md).
