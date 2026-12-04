# Every rule came from a real case

The Command Center was built in a day by trying it on real mail and correcting it the moment something was wrong. This is that log, oldest first. Family names, the school and every account are left out; the dates and the rules are real. Everything happened on 9 November 2026 unless a date says otherwise.

Rules marked **(in code)** are enforced by the program itself. The rest live in the instructions Claude sorts by, or in the product brief the board is built from.

---

**A per-token AI bill, two hours in.**
The first version sorted mail by calling Sonnet through a per-token AI gateway on the web host, with the host's scheduler running it every 15 minutes. I said: "Use the tools we already have. Do not add more cost."
*Rule now:* sorting runs as headless Claude Code on my Claude subscription, from a GitHub Actions job. The web host only shows the page; its scheduler and the AI library are gone **(in code)**.

**The Refresh link and the mail job wrote the same file.**
Once the Refresh link stopped sorting mail, the two could overwrite each other's work.
*Rule now:* three state files, each with one writer **(in code)**.

**District newsletters kept too much.**
The first rules were tightened after running them on real district newsletters.
*Rule now:* district-wide posts are read post by post, and only our school's, every elementary school's, district-wide news and optional community outings are kept.

**The board showed to-dos my partner had already done, and repeats.**
*Rule now:* a second look reads every item beside the household's sent mail, closes what is clearly handled and merges repeats. Closures are limited to to-dos and to items that exist **(in code)**.

**Utility bills surfaced as payments, and handled items reopened.**
The bills are on autopay, so they were noise; and each new review could flip an item back open.
*Rule now:* utility bills are dropped unless a payment failed or service will be cut. Once handled, an item stays handled, whatever a later review says **(in code)**.

**No scheduled run ever started at :00 or :30.**
*Rule now:* the schedule runs at :07 and :37 **(in code)**.

**My partner writes from two addresses.**
An event could look as though they were not on it when they were, and get a second invitation.
*Rule now:* my partner counts as on an event if either address is **(in code)**.

**A grid of urgency tiles.**
I called it "awful UX", and its yellow "an awful color".
*Rule now:* areas, not tiles, ranked by what is most pressing; no yellow, and no beige.

**The house panel showed the same list every day.**
It was a read-only list of top priorities, with nothing to act on and no way to clear it.
*Rule now:* the house shows only what is on me, each with its next step and a Hide button, with Undo **(in code)**.

**Household Drive files I could not edit.**
*Rule now:* every run gives me editor access, with no notification email, to anything in the household Drive I cannot already edit. Sharing my own files the other way is never automatic **(in code)**.

**One pile of 54.**
The area lists mixed 24 tasks, 17 events and 13 notes together. "Tasks and notes are different."
*Rule now:* tasks, events and notes never share a list. A task gets checked off, an event is somewhere to be, a note is read and cleared **(in code)**.

**The fix erased the areas.**
Splitting tasks from everything else put every task in one list by date. "Totally erased the categories."
*Rule now:* each area is its own card, with To do beside Worth knowing, and folds to one line **(in code)**.

**Rows repeated themselves.**
The line under a title repeated the day the date column already showed.
*Rule now:* a row never says the same thing twice. Under the title goes only what the date column does not say: a time, how late, a span, or "waiting on your reply" **(in code)**.

**A done button that broke the rows, then a check that looked like a status.**
A large round button pushed to-do rows out of line with event rows; the faint check mark that replaced it read as a status, not something to press.
*Rule now:* a small, visible checkbox at the end of each to-do row **(in code)**.

**9 to 10 November. The sorter's sign-in failed, and said the wrong thing.**
The job could not sign in to Claude, and the error on the board showed usage numbers instead of the reason. Copying the sign-in token by hand cut it short once and broke it the next time.
*Rule now:* errors show Claude's own reason, and a renewal script creates the token, checks that Claude accepts it, and only then saves it as the job's secret, so nothing is copied by hand **(in code)**.

**26 November. Email links failed on a phone.**
The link to open an email named the account in a way Gmail answers with an error on a phone.
*Rule now:* every email link names the account the way Gmail expects, and links are rebuilt from the account and the thread, so older cards were fixed too **(in code)**.
