# How the Command Center works

The detail behind [the overview](../README.md): the scheduled job, what Claude is asked to do and how its answers are checked, how the board decides where everything goes, the two things it writes outside itself, and the limits I know about. Family names, the school and every account are left out; the numbers and the rules are real.

## The scheduled job

A GitHub Actions workflow runs twice an hour from 6:07am to 10:37pm Eastern, at :07 and :37, and on demand from GitHub's Run workflow button. One run at a time, never cancelled midway, with read-only access to its own repository and a 30-minute limit. Its secrets arrive as environment variables. Each run does three things in order:

1. **Sort new mail** (below).
2. **Refresh everything else**: both calendars, the shared Docs and Sheets, the house sheets, the home-upkeep sheet and the school lunch menu. No AI. Each source fails on its own and shows its error on the board without stopping the others.
3. **Share the household Drive with me**: editor access for my own account, with no notification email, on anything in the household Drive I cannot already edit. Folders first, so their contents follow. Sharing the other way, from my Drive to the household's, is never automatic.

The run fails, so GitHub emails me, only when mail is waiting and none of it could be sorted. A sharing error never fails it.

The board's own Refresh link does step 2 only. It never sorts mail.

## Which mail it reads

Two Google accounts, the household's and my own, through three searches:

- The household inbox, without sent mail, drafts, chats, promotions, social updates and Google account notices.
- The household inbox from a short list of senders that always count, even when Gmail files them as promotions: the school's messaging, the lunch account, the sports club and the like.
- My own inbox, but only what my partner (from either of their two addresses) or the household account sends me.

The first run looked back 30 days; every run since looks back four. Mail already sorted is skipped, newest first, at most 400 a run. HTML mail is turned into text with its links kept in place, because school mail often puts its only link in the HTML. Bodies are cut at 12,000 characters. When an email looks like an invitation or a flyer, up to two PDF or image attachments under 4 MB go with it.

It also reads the last 100 emails the household account sent, quoted text stripped and cut to 400 characters each, as evidence for the second look.

## What Claude is asked to do

### The sorter

Claude Code, started from the job as a plain command: `claude -p` with JSON output, no saved session, no connectors, no user or project settings, and no tools at all. When an email has attachments, the only tool it gets is Read, limited to one temporary folder that is deleted afterwards. It signs in with a token from `claude setup-token`, which is my Claude subscription, not an API key. Sonnet by default.

Six emails go into each call and three calls run at once. New batches start only inside a 25-minute budget, and each call has 8 minutes.

The system prompt is the role, the rules and a short plain-text profile of the household: who is who, which school, which activities. Claude answers in a fixed JSON schema, one result per email:

- **Does it matter?** Noise is marked as noise and dropped.
- **The items in it**, one for every distinct thing, so a weekly digest can yield five. Each item has 15 fields: a title (60 characters at most; a to-do starts with a verb), a one-sentence summary, which child (or both, or the family), one of nine categories, one of seven kinds, one of four priorities, the due date and time, the event's dates and times, the place, the amount, and the one link to act on.

The seven kinds are **action**, **payment**, **reply** and **deadline** (the four to-dos), **event**, **news**, and **handled** for a confirmation. The four priorities run from **urgent** (within two days, or a real cost if missed) through **high** (this week, or a teacher writing personally) to **normal** and **low**.

The rules in the prompt, among them:

- Noise: marketing, newsletters, password resets, security alerts, receipts that have nothing to do with the children, group-chat chatter, store promotions, and utility bills, which are on autopay, unless a payment failed or service will be cut.
- District-wide posts are read post by post: keep our school's, anything for every elementary school, district-wide news such as snow days and registration, and optional community outings at low priority.
- A teacher writing directly about one of our children is always relevant, and high.
- A party invitation is an event for the invited child, with the RSVP date as its due date.
- A lunch balance under $5 is an urgent payment. A waitlist offer is an urgent deadline.
- A confirmation becomes a "Done:" item.
- Dates are read relative to when the email was sent, in Eastern time. Never invent a date, a time, an amount or a link.

### The second look

When anything new arrived, one more call reads every stored item beside the household account's sent mail and answers two questions: which to-dos are already handled, with a reason, and which items repeat each other. The rules: close only to-dos; close only on evidence (a later confirmation, a reply sent in the thread, a later cancellation, an offer accepted or declined); never because a date passed; never close an event, a note or a confirmation; when unsure, leave it open.

The code holds it to that. Closures apply only to known items and only to to-do kinds, and a closure is never undone by a later review, so an item cannot flicker open and closed from one run to the next.

### Checking every answer

The JSON schema Claude must answer in is generated from the same schema the code parses with, so a reply that is valid for Claude is valid for the code. Every reply is parsed before anything uses it. A reply marked as an error, an empty one or one that does not parse is an error on the board, and the emails in that batch are simply sorted again on the next run. Errors on the board are capped at five lines.

## How the board decides

The board is built on every page load from the three state files.

1. **Repeats become one card** with a count: the groups the second look found, plus anything with the same child, kind, title and event date.
2. **A card's date** is the event date for events and confirmations, and the due date for to-dos.
3. **What is still shown:** nothing done, dismissed or closed. A to-do tied only to an event that has passed is dropped. Dated to-dos stay until 14 days late, events until their last day, notes for 21 days, anything else undated for 30.
4. **Due soon** is anything dated in the next 7 days (late to-dos only for 3), plus undated urgent or high to-dos from the last 10 days, by deadline. Next up is the first of them.
5. **To-dos fall into four piles:** Late, This week (with undated urgent and high), Later, and No date. Events run soonest first; notes by priority, then newest.
6. **My partner handled** shows confirmations and to-dos closed in the last 21 days, each with Claude's reason.
7. **The calendar** shows the events on our two calendars that no item already stands for, from today to whichever is later, 34 days out or the end of the month.
8. **Areas:** the nine categories fold into four areas, and each area's card puts To do beside Worth knowing. Empty areas hide; the rest are ordered by most late, then most due this week, then most to do. The header's counts come from the same lists, so the numbers always agree.

On the page: the bottom line first ("2 late", "1 due today" or "Nothing due today") with the counts, the next school lunch, a filter by child and quick links; then Next up; then the calendar by week or month; then the areas, or everything by date; and last, one folded frame for the house, the shared lists and what my partner handled. View choices are remembered on the device.

## The two things it writes outside itself

### Add to calendar, only on a tap

Every tap re-checks Google live, so it never creates a second copy of an event:

- Already on my calendar: nothing to create; it is recorded.
- On the household calendar: I am added as a guest, and my partner too if I ask.
- On my calendar and I want my partner there: they are invited.
- Nowhere yet: it is created on the household calendar with me as a guest, so it lands on mine.

Timed events default to an hour; a deadline becomes an all-day "Due:" event. My partner counts as already on an event if either of their two addresses is, and changing the guests sends the usual invitations.

### Household Drive sharing, every run

Described above. Editor access for me, no notification email, folders first, at most three rounds a run, and it stops at the first refusal and tries again next run. It skips my own files and anything already editable by link.

## State

A private Vercel Blob store holds three JSON files, each overwritten whole by its one writer:

| File | Written by | Holds |
|---|---|---|
| `inbox.json` | the scheduled job | mail already sorted, the items, the sent-mail evidence, the second look's result, the last run and its errors |
| `live.json` | a refresh, the job's or the Refresh link's | both calendars, the shared documents, the lunch menu, the house and upkeep sheets |
| `marks.json` | my taps | done, dismissed, calendar notes, hidden house items, upkeep ticks |

The split came on the first day, when the Refresh link stopped sorting mail and the two began to overwrite each other. An idle run leaves `inbox.json` untouched. Mail is forgotten after 45 days unless one of its items is still ahead. Upkeep ticks are stored under the month or season they belong to, so they reset on their own when the period turns, with no cleanup job.

## Signing in

One password, compared as HMACs so the comparison takes the same time whatever the guess, with a short pause after a wrong one. Then a signed cookie for 365 days: http-only, secure, same-site. Every page except the sign-in page sends you to sign in without it, every server action checks it again, and so does the refresh endpoint. Pages ask search engines not to index them.

## What it costs to run

- Sorting runs on my existing Claude subscription through Claude Code, not a per-token API. The first version, on the morning of 9 November, called Sonnet through a per-token gateway on Vercel, with Vercel Cron every 15 minutes. Two hours and twenty minutes later it was replaced, after I said: "Use the tools we already have. Do not add more cost."
- An idle run never starts Claude.
- Vercel only serves the page: no AI, no scheduled jobs.
- The Google APIs and the lunch menu are free to read.
- It runs on GitHub rather than on my Mac because a Mac sleeps, and mine had shut down from a full disk.

## Limits I know about

- **GitHub's schedule is best-effort.** Scheduled runs are not guaranteed to start on time, or at all, and since 9 November GitHub has started about three a day rather than the 34 the schedule asks for. A manual run is one tap away in the meantime.
- **The look-back is four days.** An outage longer than that needs one longer run by hand to catch up.
- **A run that hits the 30-minute limit keeps nothing.** The sorted mail is written once, at the end, so a run cut off midway sorts the same mail again next time. Only a first run or a big catch-up gets near the limit.
- **Read-only is a property of the code, not of the keys.** The Google keys it borrows can send mail; the Command Center's code simply never calls anything that does.
