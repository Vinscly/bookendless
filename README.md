# Bookendless

**Your books on endlessly scrolling shelves.** Bookendless turns a list of your books into a slow, beautiful bookshelf screensaver for your TV, tablet, phone or computer. Think of it as a trophy case for your library that guests can browse.

👉 **Try it at [bookendless.app](https://bookendless.app)**

It's free to browse and use the library. There are no ads, reader accounts or mandatory sign-ups. Author submissions are optional and separate from the library.

---

## Is this safe? (The short answer: yes)

Lots of people wonder whether a free site like this is a trick to collect their information. It's a fair question, so here's exactly how Bookendless works.

- **No account, no login, no password.** Readers do not need an account or have to identify themselves. Authors may choose to email a submission.
- **No database.** There's no server holding user data. The personal library runs inside your own browser.
- **Your book list stays on your device.** When you paste or upload your books, they're saved only in your browser on that device, using the browser's built-in local storage. Nobody else, including the person who made Bookendless, can see your list.
- **No cookies, no analytics, no ad trackers.** Bookendless doesn't count your visits, follow you around the web or sell anything about you.
- **No access to your other accounts.** Bookendless never connects to Amazon, Goodreads, StoryGraph, Google or anything else you're signed into, and it can't read anything from them.
- **No payments.** It never asks for a card or for money.

If you clear your browser data, or open the site on a different device, you simply start fresh with the sample shelves.

## What *does* go over the internet

The personal library makes the following external requests:

| What | When | What's sent |
|---|---|---|
| **Fonts** | Every time the page loads | Your browser downloads the lettering styles from Google Fonts, the same way millions of websites do. |
| **Book teasers** | Only when you tap a book to pull it off the shelf | The title and author of *that one book* go to Google Books (and to Open Library if needed) to fetch a short description. Your whole list is never sent. You can switch this off with the **Book teasers** button in settings. |
| **Find in Kindle Store** | Only if you tap that button | A new tab opens an Amazon search for that book. Amazon's own privacy rules apply on their site. |

The site is hosted on **GitHub Pages**. Like any website host, GitHub may keep ordinary visitor logs such as IP addresses. Bookendless itself doesn't collect or see them.

## Public website and author submissions

The public website serves static pages and local artwork. It does not load third-party fonts, images or scripts, or add analytics, advertising trackers or affiliate tags. Following an external link is optional and the destination's own privacy rules apply.

Authors aged 18 or older, or their authorized adult representatives, may voluntarily prepare a submission email locally. If they choose to send it, the project mailbox receives their email address, submission information and attachments for editorial review, rights checks and correspondence. Private contact details are not published. Only approved public metadata and authorized artwork may appear in the catalog. Please do not include sensitive personal information. Readers do not need to submit anything or open an account. The Indie Author Shelf integration is not part of this first website release.

## Don't just take my word for it

Bookendless is **open source**. The entire app is a single file, [`library.html`](library.html), right here in this repository (open [bookendless.app/library.html](https://bookendless.app/library.html)). Anyone can read every line of it.

If you're comfortable with a computer's developer tools, you can also open the **Network** tab while using the site and watch for yourself. You can review the library's network requests described above.

## How to use it

1. Go to **[bookendless.app/library.html](https://bookendless.app/library.html)**. Sample shelves load right away so you can see how it works.
2. Tap the **⚙ gear** to open settings.
3. Under **Your books**, paste your titles one per line (for example `Dune - Frank Herbert`), or upload a CSV or TXT export from Goodreads, StoryGraph or a spreadsheet.
4. Choose a style: **Classic Library**, **Used Bookstore**, **Magical Archive** or **Romantasy**.
5. Adjust the scroll speed and lighting, then sit back and let it run.

**Tap any book** to pull it off the shelf, read a short teaser, or add it to your "up next" list. It gets a ribbon on the shelf so you can spot it later.

### On a TV

Bookendless works great on a big screen. Cast or mirror it from your phone or computer using Chromecast, Google TV, AirPlay or Fire TV. If your TV or streaming stick feels sluggish, turn on **Lighter effects** in settings.

### Add it to your home screen

On a phone or tablet, use your browser's **Add to Home Screen** option and Bookendless will open full-screen like an app.

## Who made it

Bookendless is an independent project made by a teacher and book lover. It started as a screensaver for a classroom smartboard. It isn't affiliated with Amazon, Google, Goodreads or StoryGraph.

Questions or feedback? Email **bookendlessapp@gmail.com**.
