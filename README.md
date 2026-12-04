<img src="assets/hero.svg" width="100%" alt="O'Connor Command Center: turns a household inbox into what needs me, and by when. On the left, the shared household inbox with every email already read. Four emails are picked out and become items on a phone: two late, three due this week; next up, return the field trip form; a to-do list with checkboxes; things worth knowing; and what my partner already handled. Every item is invented.">

The O'Connor Command Center is the private web app my family's mail runs through. It reads our shared household inbox, has Claude turn every email into small, plain items (what to do, for which child, by when) and puts them on one phone screen beside our calendars, the documents my partner and I share, the house projects and the school lunch menu. It has one user, me, and I built the first working version in a day.

> **Published as a write-up, not code.** The Command Center reads my family's mail, so its code stays private. Everything shown on this page, every item, date and sender, is invented.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github.com/ryanjoconnor/command-center/raw/main/assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="39 commits on day one, 11am to 11pm. 9 sources on one screen, 2 of them inboxes. 15 fields Claude fills in for every item. 3 state files, each with exactly one writer. 0 emails sent, filed or marked read." width="100%">
</picture>

<details>
<summary><b>The systems, and the rest of the numbers</b></summary>

| | |
|---|---|
| **Built** | 9 November 2026, 11am to 11pm: 39 commits and about nine layouts. A few fixes since, the last on 26 November |
| **Code** | About 4,700 lines of TypeScript: Next.js on Vercel for the board, a GitHub Actions job for the sorting, 5 runtime dependencies and no AI SDK |
| **AI** | Claude Code, run headless on my Claude subscription, Sonnet by default |
| **Reads** | 2 Gmail accounts, 2 Google calendars, the Docs and Sheets my partner and I share, 2 house-project sheets, a home-upkeep sheet, a public school lunch menu |
| **Writes** | A calendar event or invitation, only when I tap; editor access for me on the household Drive; its own three state files. Never an email |
| **Running** | Since 9 November 2026: 82 runs to 4 December, 76 of them clean |
| **Tests** | None. It is a personal tool with one user; its guards live in the code and in the schema every answer must match |

</details>

## The problem it solves

My partner reads our shared household inbox first, so by the time I open it everything shows as read, and nothing tells me what still needs me. The mail that matters (school, sports, appointments, the house) arrives between newsletters and promotions, and the thing to do is usually buried in the fourth paragraph of a digest.

I wanted to see in five seconds which parts of family life need me, and to act on any of it with one tap. So the Command Center replaces reading the inbox.

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github.com/ryanjoconnor/command-center/raw/main/assets/run-dark.svg">
  <img src="assets/run-light.svg" alt="One run, start to finish: Schedule, twice an hour, off the hour. Find new mail: three searches over two inboxes, skipping mail already sorted. Then, inside a sealed box marked Claude Code, headless, with no tools, connectors, settings or memory, on my Claude subscription: Sort, six emails a call, three calls at once, fifteen fields each; and Second look, which closes a to-do only on evidence and merges repeats. Every answer leaves the box through a schema check. Then plain code: Save, rewritten only if something changed; Refresh the rest, calendars, Drive, sheets and the lunch menu, no AI; Share, editor access for me on the household Drive, no email. A dashed bypass: no new mail, Claude never starts." width="100%">
</picture>

1. **On a schedule.** A GitHub Actions job runs twice an hour from 6am to 10:30pm, off the hour, because GitHub never started the runs set for :00 and :30.
2. **Find new mail.** Three Gmail searches over two accounts: the household inbox without promotions, social and account notices; a short list of senders that always count even when Gmail files them as promotions; and, from my own inbox, only what my partner or the household account sends me. Mail already sorted is skipped.
3. **Sort.** Claude Code runs headless, six emails to a call and three calls at once. It gets no tools, no connectors, no settings and no memory between runs, and must answer in a fixed schema: whether each email matters, and if it does, one item for every distinct thing in it, with 15 fields from a plain title to the one link to act on.
4. **Check.** Every answer is parsed against that schema before anything uses it. An email with no valid answer is simply sorted again on the next run.
5. **Second look.** When anything new has arrived, Claude reads every item beside the mail the household account has sent, closes the to-dos that are clearly done and merges the repeats. It may close only to-dos, only on evidence, and never because a date passed. Once closed, an item stays closed.
6. **Save, refresh, share.** The sorted mail is saved only if something changed. Then plain code with no AI refreshes the calendars, the shared Docs and Sheets, the house sheets and the lunch menu, and gives me edit access to anything new in the household Drive.

With no new mail, Claude never starts and nothing is rewritten. [The full write-up](docs/how-it-works.md).

## What the board shows

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github.com/ryanjoconnor/command-center/raw/main/assets/sorting-dark.svg">
  <img src="assets/sorting-light.svg" alt="From email to board. An invented school newsletter, This week at school, with five lines. Claude turns four of them into items: a deadline, return the field trip form, due Thursday; a payment, top up the lunch balance, urgent; an event, early dismissal Wednesday at 12:30; and news, the book fair next week. The fifth line, a store promotion, is dropped as noise. On the board the two to-dos sit under To do, This week, and the event and the news under Worth knowing. Days later a sent reply in the thread shows the form went in, and the second look moves it to My partner handled." width="100%">
</picture>

The page leads with the bottom line ("2 late", or "Nothing due today"), then the one most pressing thing, then the week or month on a calendar. Below that, each area of family life (school, sports and camps, the social calendar, home and health) is a card that puts To do beside Worth knowing, most pressing area first. The house and what my partner already handled sit in one folded frame at the bottom.

Rows offer the next step, not just "done": the email, or the site where the work happens, and for anything with a date, Add to calendar. That tap checks Google live first, so it never makes a second copy, and it can invite my partner too, but only if they are not on the event already.

## One writer per file

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github.com/ryanjoconnor/command-center/raw/main/assets/writers-dark.svg">
  <img src="assets/writers-light.svg" alt="One writer per file. Three writers, each with one arrow to its own file in a private blob store. The scheduled job writes inbox.json, the sorted mail and items. A refresh, the job's or my Refresh link, writes live.json: calendars, Drive and lunch. My taps write marks.json: done, dismiss, hide, added to calendar, upkeep ticks. A crossed-out line shows the scheduled job never writes what I tapped. The board reads all three files on every page load." width="100%">
</picture>

The state is three JSON files in a private store, split by who writes them, not by what they hold. The sorting job never touches what I tapped, my taps never touch the sorted mail, and the Refresh link on the page re-reads the calendars and documents without sorting anything. The board builds itself from all three on every page load.

## What it will never do

- Send, label, archive or mark read a single email. Its code only reads mail.
- Put anything on a calendar without my tap, or add an event that is already there.
- Share my own files into the household Drive. That direction is always my call.
- Invent a date, a time, an amount or a link.
- Close a to-do because its date passed, or close an event or a note at all.

## Design choices that carry over

- **Give the model nothing it does not need.** The sorter can read the email in front of it and answer. No tools, no connectors, no settings, no memory.
- **Trust the schema, not the prose.** Every answer is parsed before it is used, and a bad answer is retried on the next run, never guessed at.
- **Don't let the model change its mind.** Once an item is handled, a later review cannot reopen it.
- **An idle run costs nothing.** No new mail, no model call, no write.
- **Split state by writer.** Give each file one writer and a whole class of overwrite bugs disappears.
- **Reset by changing the key, not with a cleanup job.** A home-upkeep tick is stored under its month or season, so it clears itself when the period turns.
- **Use what you already pay for.** The first version called a per-token AI service from the web host. Two hours later it ran on the Claude subscription I already had, through Claude Code on GitHub's runners.

## How I built it

I am not an engineer by training. I designed the Command Center, set its rules and made every call on how it looks and behaves, and Claude Code wrote the code under that direction. The first working version took one day, 9 November 2026: 39 commits between 11am and 11pm, about nine of them new layouts. One version was a grid of urgency tiles, which I called "awful UX"; a later one put every to-do in a single list, and I sent it back because it "totally erased the categories". The areas with To do beside Worth knowing are what survived.

Every rule it runs on came from something that went wrong, and [the dated log](docs/rules-from-failures.md) has each one.

The graphics on this page are drawn by code as well, so they rebuild when the numbers change: [graphics/](graphics/).

## Where it fits

The Command Center is the one system in this series built for home rather than work. It reads Google through the same keys as my [custom connectors](https://github.com/ryanjoconnor/custom-connectors), and it shares a habit with [Front Desk](https://github.com/ryanjoconnor/front-desk) and [Ad Shop](https://github.com/ryanjoconnor/ad-shop): the AI decides what something means, and plain code decides what is allowed to happen next.
