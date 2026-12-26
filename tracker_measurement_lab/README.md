# The tracker measurement lab

You open a browser's own developer tools and measure a website: who it contacts, which cookies it leaves behind, and
if one of its scripts is fingerprinting you. First you do it with a guide, on two made-up sites where you can check
every number. Then you do it on your own, on real sites that you pick.

**Time:** about 30 minutes the first time you set it up (mostly downloads), about 60 minutes for Part 1, and about
3 to 4 hours for Part 2. You can spread Part 2 over a few days, but do all the visits to one site on the same day.

You don't need to know Docker or the command line. Do the steps in order. Every step says what you should see when
it worked. If you see something else, go to [Troubleshooting](#troubleshooting) before you go on.

> The lab's browser is cut off from the internet and can only open the lab's own sites. It never touches the
> browser, cookies or history on your computer. Don't type real passwords or personal information into it.

## Contents

- [What you will learn](#what-you-will-learn)
- [What you are building](#what-you-are-building)
- [What you need](#what-you-need)
- [Step 1. Install Docker](#step-1-install-docker): [Windows](#windows), [Mac](#mac), [Linux](#linux),
  [or use a virtual machine](#or-use-a-virtual-machine)
- [Step 2. Open a terminal and check Docker](#step-2-open-a-terminal-and-check-docker)
- [Step 3. Download the lab](#step-3-download-the-lab)
- [Step 4. Start the lab](#step-4-start-the-lab)
- [Step 5. Check the lab](#step-5-check-the-lab)
- [Step 6. Open the lab's screen](#step-6-open-the-labs-screen)
- [Part 1. The guided measurement](#part-1-the-guided-measurement)
- [Part 2. Measure real sites on your own](#part-2-measure-real-sites-on-your-own)
- [What to hand in](#what-to-hand-in)
- [Stop the lab, and come back later](#stop-the-lab-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [What each file is](#what-each-file-is)

## What you will learn

When you're done, you can:

- set up a browser so that you measure the website and not your own history
- count a page's third-party requests, and say which companies are behind them
- tell if a cookie can work as an ID
- find a script that takes a fingerprint, and say what you saw it do
- repeat the measurement with blocking on, and find what still gets out
- write it all down so somebody else can repeat it, and say what it does not prove

## What you are building

Docker runs small, separate Linux systems called **containers** on your computer. This lab starts ten:

| Container | What it does |
|---|---|
| `recipes` | Site A, `recipes.example`, a practice recipe site |
| `trails` | Site B, `trails.example`, a practice hiking site |
| `filenook`, `tallowick`, `larkspan`, `bidwick`, `printmoss` | Five made-up companies that those sites use |
| `dns` | Turns the lab's names into addresses |
| `browser` | A real Chrome with its own developer tools, on one screen |
| `view` | Shows that screen in your own web browser, at `http://localhost:6082`, on your computer only |

The first nine are on a closed network with no way to your home network or the internet.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux. A virtual machine running Linux also works: see [Or use a virtual machine](#or-use-a-virtual-machine).
- 8 GB of memory or more, and 15 GB of free disk space.
- Internet for steps 1 to 4 (about 1.2 GB of downloads, plus Docker itself) and for Part 2. Part 1 runs offline.
- On Windows: an administrator's password once, if WSL 2 (the part of Windows that Docker runs on) was never turned on.
- For Part 2: Chrome, Edge, Firefox or Safari on your own computer.

Everything here is free for personal and classroom use.

This lab was tried on an Apple silicon Mac (macOS), with the Linux images for both processor types: `arm64`, and `amd64`
(what most Windows computers and Intel Macs use) in emulation. It was not tried on a Windows computer, an Intel Mac or a
Linux computer: the install steps for those come from Docker's own pages, read in December 2026. The virtual machine was
tried with the tracker lab, not with this one.

## Step 1. Install Docker

Already have Docker? Go to [step 2](#step-2-open-a-terminal-and-check-docker).

### Windows

1. Find out which processor you have: click **Start**, type `About your PC`, press **Enter** and read the line
   **System type**. It says **x64-based processor** (most computers) or **ARM-based processor**.
2. Open <https://docs.docker.com/desktop/setup/install/windows-install/> and click the download button for that
   processor: **Docker Desktop for Windows - x86_64** for x64, or **Docker Desktop for Windows - Arm (Early Access)** for ARM.
3. Open your **Downloads** folder and double-click **Docker Desktop Installer**.
4. It asks how to install. Leave **per-user** selected. This way the installer doesn't need an administrator.
5. If it asks about **WSL 2**, leave it selected. Go on until the install is finished, and click **Close**. If it asks
   you to restart the computer, do that and sign in again.
6. Click **Start**, type `Docker Desktop` and press **Enter**. Read the agreement and click **Accept** if you agree.
   You can skip signing in and skip any survey.
7. If it says WSL is missing or needs an update: click **Start**, type `PowerShell`, right-click **Windows
   PowerShell**, choose **Run as administrator** and click **Yes**. Type `wsl --install --no-distribution` if it's missing,
   or `wsl --update` if it's old, and press **Enter**. Wait until it is done, restart the computer, and do number 6 again.

**It worked if** the bottom left corner of the Docker Desktop window says **Engine running**.

### Mac

1. Find out which chip you have: click the **Apple menu** (top left), then **About This Mac**. It says **Chip:
   Apple M...** (Apple silicon) or **Processor: Intel**.
2. Open <https://docs.docker.com/desktop/setup/install/mac-install/> and click the download button for that chip.
3. Open your **Downloads** folder, double-click **Docker.dmg**, and drag the **Docker** icon onto the
   **Applications** folder in the window that opens.
4. Open **Applications** and double-click **Docker**. If your Mac asks whether to open it, click **Open**.
5. Read the agreement and click **Accept** if you agree. You can skip signing in and skip any survey.

**It worked if** the bottom left corner of the Docker Desktop window says **Engine running**.

### Linux

These commands use Docker's own install script. It supports Ubuntu, Debian, Fedora and others.

1. Open a terminal (on Ubuntu: press `Ctrl + Alt + T`).
2. Make sure `curl` is there. On Ubuntu or Debian:

   ```
   sudo apt-get update && sudo apt-get install -y curl
   ```

   When it asks for your password, type it and press **Enter**. Nothing shows while you type. That's normal.
3. Run these one at a time, pressing **Enter** after each:

   ```
   curl -fsSL https://get.docker.com -o get-docker.sh
   ```
   ```
   sudo sh get-docker.sh
   ```
   ```
   sudo systemctl enable --now docker
   ```
   ```
   sudo usermod -aG docker $USER
   ```

4. **Restart the computer.** The last command lets you use Docker without `sudo`, and it only counts after that.
   (It also gives your account full control of the computer through Docker, so do this only on your own machine.)

**It worked if** step 2 below prints two version numbers.

### Or use a virtual machine

You can't or don't want to run Docker on your computer? Make a Linux virtual machine: follow [VM_SETUP.md](../VM_SETUP.md)
to the end of its step 7. Count on 1 to 2 hours extra the first time. Then come back here and do everything **inside** the
virtual machine. This is different for this lab:

- Skip steps 1 to 3 here: that guide installs Docker and downloads the labs. In the virtual machine's terminal, run
  `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_measurement_lab` and go on with [step 4](#step-4-start-the-lab).
- The address in step 6 is `http://localhost:6082`, not `6080`. Open it in the browser **inside** the virtual machine.
- The lab shows a whole browser in there, so it needs space. Set the virtual machine's screen to 1920 x 1080 if you can,
  and press `F11` to make its browser full screen.
- You can do Part 2 in the virtual machine too, in its Firefox. Write down that you used one.

## Step 2. Open a terminal and check Docker

A **terminal** is a window where you type commands. You type (or paste) one line, press **Enter**, and wait until
the prompt comes back before the next one.

| Your computer | Open the terminal | Paste with |
|---|---|---|
| Windows | Click **Start**, type `PowerShell`, press **Enter** (the normal one, not as administrator) | Right-click |
| Mac | Press `Cmd + Space`, type `Terminal`, press **Enter** | `Cmd + V` |
| Linux | `Ctrl + Alt + T`, or find **Terminal** in your apps | `Ctrl + Shift + V` |

On Windows and Mac, Docker Desktop has to be open and say **Engine running**. Then run:

```
docker version
```
```
docker compose version
```

**It worked if** the first one prints a **Client** part and a **Server** part, with **25** or higher as the server
Engine's version, and the second one prints `Docker Compose version` and a number.

## Step 3. Download the lab

Use the three commands for your computer, one at a time. They go to your home folder, download the lab and unpack it.

**Windows (PowerShell):**

```
cd ~
```
```
curl.exe -L -o labs.zip https://github.com/marbendill/HumanBehaviorsPrivacy_Labs/archive/refs/heads/main.zip
```
```
tar.exe -xf labs.zip
```

**Mac or Linux:**

```
cd ~
```
```
curl -L -o labs.tar.gz https://github.com/marbendill/HumanBehaviorsPrivacy_Labs/archive/refs/heads/main.tar.gz
```
```
tar -xf labs.tar.gz
```

Then, on every computer, go into the lab's folder and list what is in it:

```
cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_measurement_lab
```
```
ls
```

**It worked if** the list has `browser`, `compose.yaml`, `images`, `README.md`, `resolv.conf`, `results.csv` and
`server`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_measurement_lab` line again first.

## Step 4. Start the lab

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It can take 5 to 20 minutes, depending on your internet, and
prints a lot of text. Leave the window open and wait for the prompt to come back.

**It worked if** the last lines say **Healthy** for all ten containers (their names start with
`tracker-measurement-lab-`) and there is no line with `Error`.

## Step 5. Check the lab

```
docker compose exec browser check
```

This takes about half a minute, longer on a slow computer. It opens the lab's sites by itself and tests that the lab is cut off.

**It worked if** you see this:

```
== the lab works (watch the lab's screen: the browser drives itself)
PASS  stats.trails.example is another name for tallowick.example
PASS  site A: 13 requests, 8 of them to 4 other domains
PASS  site A again: a fifth domain joins, and the two shared files come from the browser's own copy
PASS  site B: 12 requests, 6 of them to 3 other domains, and 2 more to an alias of the analytics company
PASS  the ad company gets the same ID on both sites, the analytics company a different one
PASS  a new, empty browser gets a new ad ID, but the fingerprint is the same number
PASS  with the blocker, site A still reaches 1 other domain and site B none, but the alias gets through
== the lab is cut off
PASS  the lab's browser cannot reach the internet
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab's browser has no route out
all checks passed
```

![The check in a terminal: 11 lines that start with PASS, and a last line that says all checks passed](images/01-check.png)

The check starts the lab over when it is done, so don't run it in the middle of a step.

## Step 6. Open the lab's screen

1. Open the web browser you normally use (Chrome, Edge, Firefox or Safari).
2. Click the address bar at the top, type `http://localhost:6082` and press **Enter**. Type the `http://` too.
3. Make the window as big as you can.

**It worked if** you see a second browser inside the page, on a page called **Practice lab**, with a dark blue bar
at the bottom:

![The lab's screen, open for the first time: Chrome on the page Practice lab with links to site A and site B, and the bar at the bottom with the buttons Start over and Start over with the blocker](images/02-first-open.png)

From here on, **the lab's browser** means the one inside the page. The bar has two buttons:

| Button | What it does |
|---|---|
| **Start over** | A new, empty browser with no blocker: no cookies, no history. The practice companies forget you too |
| **Start over with the blocker** | The same, but with a blocker that has five domains on its list |

Both close the lab's browser and open a new one in a few seconds. Two settings of the developer tools stay as you
left them: **Disable cache** and the columns of the request list.

Good to know:

- The lab's browser has bookmarks under its address bar: **Start page**, **Domain owners** and **Extensions**.
- Use the menus and right-clicks this guide describes, not shortcuts such as F12. Your own browser may catch a
  shortcut before the lab's browser gets it.
- The small gray handle on the left edge belongs to the program that shows the screen. You don't need it.
- The lab hands out its IDs from a counter, so yours should be the same as the ones in the pictures if you did the
  same steps. (Only the fingerprint, `device`, can be different on your computer.) A real tracker uses random ones. What
  matters is always which values match.

## Part 1. The guided measurement

You measure site A, then site B, then both again with a blocker. Keep a copy of the
[results table](#110-write-it-down) next to you and fill it in as you go.

### 1.1 A clean setup

If your browser is full of old cookies and extensions, you measure your own history as much as the website. So start
with an empty browser, and open the tools before you load the page: they only record while they're open.

1. Click **Start over** and wait until the lab's browser is back.
2. Right-click an empty white part of the page **Practice lab** and choose **Inspect**. The developer tools open on the
   right.

   ![The menu after a right-click on the page, with Inspect as its last line](images/03-inspect.png)

3. At the top of the tools, click **Network**. (Don't see it? Click the **»** next to the last tab.)
4. Check the box **Disable cache**. Leave **Keep log** off, so every page starts with an empty list. (Other versions
   of Chrome, and Edge, call it **Preserve log**.)

   ![The Network panel, still empty, with a box around Disable cache, which is checked, and Keep log, which is not](images/04-network-setup.png)

5. Click the address bar of the lab's browser, type `https://recipes.example` and press **Enter**.
6. Look at the bottom left of the Network panel.
7. Right-click the column title **Name**, and click **Domain** in the menu. Now each row says who it went to.

   ![The menu after a right-click on a column title, with Domain in the list](images/05-domain-column.png)

**Expected:** `13 requests` at the bottom, for a page with two recipes.

![Site A in the lab's browser with 13 rows in the Network panel, the Domain column, and a box around 13 requests](images/06-site-a.png)

**What it means:** a request is your browser asking a server for one thing, such as a picture. This page needed 13.

### 1.2 What the cache hides

1. Click **Disable cache** again, so the box is empty.
2. Click the **Start page** bookmark, then type `https://recipes.example` again and press **Enter**. Do both once more.
3. Look at the **Size** column. (Don't see it? Drag the edge between the page and the tools to the left.)

**Expected:** the rows `cards.css` and `icons.svg` say **(disk cache)** or **(memory cache)** instead of a size.

![The request list with the cache on: cards.css and icons.svg say disk cache or memory cache in the Size column](images/07-cache.png)

4. In your terminal, ask the lab's servers what they received:

   ```
   docker compose exec browser received
   ```

   There is one line for every page load. In the last one, `filenook.example` is missing: those two files came from
   the browser's own copy, so Filenook's server never got a request.

**What it means:** with the cache on, the list shows more than the company got. That's why you turn it off.

5. **Check Disable cache again.** The rest of the lab needs it.

### 1.3 Who else was contacted?

1. Click **Start over** and wait. Right-click the page, choose **Inspect**, and click **Network**.
2. Check that **Disable cache** is still on, then open `https://recipes.example`.
3. Click the column title **Domain** to sort the list.
4. Click **More filters**, then **3rd-party requests**. Press `Esc` if the menu stays open.

   ![The menu More filters, open, with a box around 3rd-party requests](images/08-more-filters.png)

5. Count the rows for each domain.
6. Click the bookmark **Domain owners**, and look each domain up.

**Expected:** `8 / 13 requests`:

![The eight third-party rows of site A, sorted by domain, with a box around 8 / 13 requests](images/09-third-party-a.png)

| Domain | Requests | Company |
|---|---|---|
| `filenook.example` | 2 (`cards.css`, `icons.svg`) | Filenook, shared files |
| `idmatch.example` | 1 (`match`) | Larkspan Ads |
| `larkspan.example` | 3 (`ad.js`, `banner.svg`, `view`) | Larkspan Ads |
| `tallowick.example` | 2 (`count.js`, `hit.gif`) | Tallowick, analytics |

**What it means:** that's 8 requests to 4 domains, but only 3 companies. You can't tell that from the names, so you
have to look them up. And the two pictures from `static.recipes.example` are not in this list. That's a different
address but the same **site**, because `recipes.example` is the part that somebody registers.

A third party is not always a tracker: Filenook sent a style sheet and an icon, and never set a cookie.

### 1.4 What did they send?

1. Open `https://recipes.example` again. The filter is still on.
2. Click the row that starts with **view**, then the tab **Headers**. Read **Status Code**, and under
   **Response headers** read **Location** and **Set-Cookie**.

   ![The Headers tab of the request view: status 302 Found, and the same 16-character ID in Location and in Set-Cookie](images/10-headers.png)

3. Click the tab **Initiator**. It shows who asked for this request.

   ![The Initiator tab: the page loaded ad.js, ad.js asked for view, and view led to match on idmatch.example](images/11-initiator.png)

4. Click the row that starts with **hit.gif**, then the tab **Payload**.

   ![The Payload tab of hit.gif with four lines: visitor, site, title and screen](images/12-payload.png)

**Expected:**

- `view` has the status **302**, meaning "go to another address". **Location** is at `idmatch.example` and has an ID in
  it, and **Set-Cookie** has that same ID.
- The initiator chain is the page, then `ad.js`, then `view`, then `match`.
- `hit.gif` sent a visitor number, the site, the title of the page and your screen size.

**What it means:** Larkspan gave you a number and handed it to a second domain. That's **cookie syncing**. The recipe
site only put in Larkspan's script, and that script brought in the second domain. And `hit.gif` is a picture you never
see: it's only there so that your browser makes the request.

This was your second visit since you started over, so there's one more row now: `win`. The next step is about that.

### 1.5 One visit is one sample

1. Click **Start over**, open **Inspect** and **Network**, and open `https://recipes.example`.
2. Turn on **More filters**, **3rd-party requests**. Write down the number at the bottom.
3. Click the round arrow next to the lab browser's address bar to load the page again. Write down the number.
4. Do that one more time.

**Expected:** `8 / 13`, then `9 / 14`, then `8 / 13`. The extra row on the second visit is `win`, from
`bidwick.example`.

![The second visit to site A: 9 / 14 requests, with a box around the row win from bidwick.example](images/13-second-visit.png)

**What it means:** Bidwick is an ad buyer. In this lab it shows up on every second visit to a site, because the lab
was built that way. Real ads aren't that regular, but the point is the same: one visit is one sample. Visit a few
times and write down the lowest and the highest number.

### 1.6 Cookies: whose, how long, and is it an ID?

1. Click **Start over**, open **Inspect** and **Network**, and open `https://recipes.example`.
2. At the top of the tools, click **Application**. (Don't see it? Click the **»** next to the last tab.)
3. On the left, under **Storage**, click the small arrow in front of **Cookies**, then click
   `https://recipes.example`. Drag the edges of the columns if a value is cut off. **Expires** shows a date, or
   **Session** for a cookie that goes away when the browser closes.

   ![The cookie table of site A with four rows: im_uid, ls_uid, tw_id and units](images/14-cookies-a.png)

4. Open `https://trails.example`, and click `https://trails.example` under **Cookies**.

   ![The cookie table of site B with three rows: im_uid and ls_uid with the same values as on site A, and tw_id with a different one](images/15-cookies-b.png)

**Expected** on site A (count from today to the date in **Expires**):

| Cookie | Domain | How long | What it is |
|---|---|---|---|
| `im_uid` | `idmatch.example` | 365 days | Larkspan's ID, on its second domain |
| `ls_uid` | `larkspan.example` | 365 days | Larkspan's ID |
| `tw_id` | `recipes.example` | 400 days | Tallowick's visitor number |
| `units` | `recipes.example` | Session | A setting, `metric` |

On site B, `im_uid` and `ls_uid` have the **same** values as on site A. `tw_id` has a **different** one.

**Is it an ID?** The Princeton researchers who measured a million websites in 2016 called a cookie an ID only if it
passed all four of these tests ([their paper](https://www.cs.princeton.edu/~arvindn/publications/OpenWPM_1_million_site_tracking_measurement.pdf)):

1. It expires more than 90 days from now.
2. Its value is 8 to 100 characters long.
3. The value stays the same during the whole measurement.
4. The value is clearly different on another machine.

`ls_uid` passes the first three: a year, 16 characters, and the same on both sites. `units` fails the first one. You
come back to test 4 in step 1.8.

**What it means:**

- Your browser sent the same number to Larkspan from both sites. So Larkspan can put the soup and the hike together,
  and neither site had to tell the other one anything.
- `tw_id` looks like the site's own cookie, but Tallowick's script saved it there. If you only count third-party
  cookies, you miss that one.
- Tallowick's script asks for two years and gets 400 days, because
  [Chrome doesn't keep any cookie longer](https://developer.chrome.com/blog/cookie-max-age-expires).
- A cookie that passes the tests **can** work as an ID. The tests don't tell you what the company does with it.

### 1.7 Find the fingerprinting script

A site can also recognize your computer without saving anything on it. One way is a **canvas**, a blank picture that a
script can draw on. Fonts and smoothing can differ a little from one device to the next, so the same text can give
slightly different pixels.

1. Click **Start over**, open **Inspect** and **Network**, and open `https://trails.example`.
2. Sort by **Domain** and turn on **More filters**, **3rd-party requests**. Count the rows.

   ![The six third-party rows of site B, with a box around the two rows from printmoss.example](images/16-third-party-b.png)

3. At the top right of the tools, click the three dots, then **Search**. (In some versions it's under **More tools**. The
   other three dots, further up, are the browser's own menu.) A search box opens at the bottom.
4. Type `getContext` in it and press **Enter**. A script uses that word to get ready to draw.
5. Now search for `toDataURL`. That word reads the picture back.

   ![The Search panel with toDataURL typed in and one result: check.js from printmoss.example, line 8](images/17-search.png)

6. Click the line with the result. The script opens. Close the search box with the **x** on its right side, scroll to the
   top of the script and read all of it. (More room? The two small buttons left and right above the script hide the lists
   next to it.)

   ![The script check.js, lines 1 to 31](images/18-check-js.png)

**Expected:** `6 / 12 requests`, to 3 domains: 3 to `larkspan.example`, 1 to `idmatch.example` and 2 to
`printmoss.example`. `getContext` is in two files, `check.js` and `elevation.js`. `toDataURL` is in one, `check.js` on
line 8.

**What it means:**

- `elevation.js` is the trail site's own script. It draws the hill you see on the page. So using a canvas is not
  fingerprinting yet.
- `check.js` makes a picture (lines 4 to 8) and never puts it on the page. It reads the picture back. It makes a sound
  and never plays it (lines 10 to 16). It asks for your graphics card, browser, language, time zone and screen size
  (lines 18 to 26). It mixes all of that into one number called `device`, and sends it to `printmoss.example` (lines
  27 to 33).
- No single line proves it. Those signs together show that it makes a number for your device and sends it home. What the
  company does with that number isn't in the script.

**Tallowick** isn't in this list. Write down if you think the trail site uses it. You'll find out in step 1.9.

### 1.8 Delete everything, and look again

1. Click **Network**, then the row **report**, then **Payload**. Write down the value of **device**.

   ![The Payload tab of the request report, with a box around device](images/19-device-before.png)

2. Click **Application**, then **Cookies**, then `https://trails.example`. There are 3 cookies. Write down the value of
   `ls_uid`.
3. On the left, near the top, click the line **Storage** (under **Service workers**). Check the box **Third-party
   cookies** too, and click **Clear selected**. (Other versions call it **Clear site data**.)

   ![The Storage page with a box around the checked box Third-party cookies and around the button Clear selected](images/20-clear.png)

4. Click `https://trails.example` under **Cookies** again. The table is empty.
5. Load the page again with the round arrow, and look at the cookies.

   ![The cookie table after clearing and one new visit, with four rows: im_uid, ls_uid, tw_id and bw_id](images/21-cookies-after.png)

6. Click **Network**, **report**, **Payload** again, and compare **device** with what you wrote down.

   ![The Payload tab of the new request report: device has the same value as before](images/22-device-after.png)

**Expected:** `ls_uid`, `im_uid` and `tw_id` have new values. **device** is the same as before. And the table has a
fourth row that wasn't there before you cleared it: `bw_id`.

**Where does `bw_id` come from?** It didn't survive the clearing, and it isn't an old cookie coming back. This was your
second visit to site B since you started over, and on every second visit Larkspan sells the ad space to **Bidwick**
(step 1.5). Bidwick's request `win` is in the list too, so this visit has 13 requests, not 12. The answer to `win`
saved a cookie of Bidwick's own, `bw_id`, for 90 days. So:

- You cleared 3 cookies, made one visit, and have 4. Clearing takes away the old IDs. It doesn't stop new ones.
- `bw_id` is set for exactly 90 days, and test 1 asks for **more** than 90. So by the rule it's not an ID cookie, even
  though it holds a 16-character number that Bidwick made for you. A rule like this has to draw a line somewhere, so
  write down the cookies that land right next to it.
- If you compare "before" with "after" and don't notice that the second visit had one more company, you'd think the
  clearing caused it.

**What it means:** you didn't save the fingerprint, so you can't delete it. It stayed the same after everything else
changed. It does **not** show that the number is unique, because there's only one browser here to compare.

The new `ls_uid` is close to test 4: a fresh start got a different value. The researchers used two machines, so this is a
shortcut. If you use it, write that down.

### 1.9 The same visits with a blocker

1. Click **Start over with the blocker**. Click the bookmark **Extensions** to see it: one extension, with a
   list of five domains. Then click the bookmark **Start page**.
2. Open **Inspect** and **Network**, and open `https://recipes.example`.
3. Sort by **Domain** and turn on **More filters**, **3rd-party requests**.

   ![Site A with the blocker: 4 / 9 requests, two rows from filenook.example and two red rows that say blocked](images/23-blocked-a.png)

4. Open `https://trails.example`, and look at the third-party rows.
5. Turn **3rd-party requests** off again, and look at the rows that are not red.

   ![Site B with the blocker and the filter off: two red rows, and a box around count.js and hit.gif from stats.trails.example](images/24-blocked-b.png)

**Expected:**

| | Third-party rows | Blocked | Got out |
|---|---|---|---|
| Site A | 4 of 9 | 2 (`ad.js`, `count.js`) | 2, both Filenook |
| Site B | 2 of 8 | 2 (`ad.js`, `check.js`) | 0 |

**What it means:** don't count the rows, count what got out. On site A that went from 8 to 2. Only 2 requests were
blocked, and the other 4 never got made: with no `ad.js` there's no banner, no ID and no second domain.

Site B looks like a perfect score. But there's a `count.js` from `stats.trails.example` that isn't red. On site A, that was
the name of Tallowick's script.

6. Click **Start over** (no blocker), open **Inspect** and **Network**, and open `https://trails.example`.
7. Click the row **count.js**, then **Headers**, and find **Remote Address** under **General**.
8. Open `https://recipes.example` and do the same with its **count.js**.

   ![The Headers tab of count.js on site B, with a box around the Remote Address](images/25-alias.png)

9. In your terminal, ask the lab's DNS who is behind the name:

   ```
   docker compose exec browser getent hosts stats.trails.example
   ```

**Expected:** the same address both times, `10.20.22.32:443`, and the answer in the terminal is
`10.20.22.32     tallowick.example stats.trails.example`.

**What it means:** the trail site does use Tallowick. It gave Tallowick a name under its own domain, with a **CNAME**, an
alias in DNS. So Chrome's filter counts it as the same site, and the lab's blocker is looking for the name
`tallowick.example`, so it lets it through. On the real web, a lot of sites can share one address, so a matching address
is only a hint. The DNS record is the evidence.

The blocker here is a list of five names, written for this lab. It says nothing about how good a real one is.

### 1.10 Write it down

One column for each visit. This is what yours should look like for the first visit to each site (use your own date, and read
the browser's version at the top of `chrome://version`). For some cells you have to look once more: search site A's scripts
as in step 1.7 (`toDataURL` isn't in any of them), and open the cookie tables as in step 1.6 with the blocker on.

| | Site A | Site B | Site A, blocker | Site B, blocker |
|---|---|---|---|---|
| Date and time | | | | |
| Browser and version | | | | |
| Setup | new profile, cache off | new profile, cache off | same, blocker on | same, blocker on |
| Requests listed | 13 | 12 | 9 | 8 |
| Third-party rows | 8 | 6 | 4 | 2 |
| Third-party requests that got out | 8 | 6 | 2 | 0 |
| Third-party domains reached | 4 | 3 | 1 | 0 |
| Companies behind them | 3 | 2 | 1 | 0 |
| Third-party cookies that can work as an ID | 2 | 2 | 0 | 0 |
| First-party cookies that can work as an ID | 1 (`tw_id`) | 1 (`tw_id`) | 0 | 1 (`tw_id`) |
| Fingerprinting script | not found | `check.js`, line 8 | not found | blocked |
| The filter missed | nothing found | 2 (Tallowick's alias) | nothing found | 2, and they got out |

**Which site is worse?** Site A has more requests. Site B has the fingerprinting and the hidden tracker. That's why
you write it all down, and not just one score.

## Part 2. Measure real sites on your own

Now you measure three popular websites that you pick. You do this in the browser on your own computer, **not** in the
lab: the lab has no way to the internet. You can stop the lab first if you want.

There's no answer to look up here. Two people who measure the same site on the same day can get different numbers,
and both can be right.

### The rules: be a normal visitor

- **Load the page and look.** That's all you do to the site. No scanning, no scripts or tools that load pages for you, no
  changing addresses to see what happens, and no loading a page over and over. The steps below need about six visits to
  each site. That's all.
- **No logins.** Don't sign in, and don't measure a site where you need an account.
- **Type nothing about yourself.** No name, email, address or search that says something about you.
- **Use a new profile**, never your everyday browser window. Your own cookies and logins would end up in your results.
- **Pick sites that are fine to show other people**: news, weather, recipes, sports, shopping, travel, games. Not your bank,
  your doctor, your school or your job.
- **Keep IDs short in your notes.** A cookie's value is a number for *you*. Write down its first 4 characters and its
  length, not all of it.

### 2.1 Pick three sites, and guess first

Pick two sites of the same kind (such as two news sites) and one of a different kind. Before you open them, write down
your guess: which one contacts the most companies?

### 2.2 Set up your browser

Use the **same browser** for all three. Chrome and Edge have the same tools as the lab, so they're the easiest. Make a
new profile, and don't sign in to it:

| Browser | New profile | Developer tools |
|---|---|---|
| **Chrome** | Profile icon at the top right, **Add Chrome profile** ([Google's steps](https://support.google.com/chrome/answer/2364824)) | Right-click the page, **Inspect** ([Google](https://developer.chrome.com/docs/devtools/open)) |
| **Edge** | Profile icon, **Set up a new profile**, and start without your data ([Microsoft's steps](https://support.microsoft.com/en-us/edge/sign-in-and-create-multiple-profiles-in-microsoft-edge)) | Right-click the page, **Inspect** ([Microsoft](https://learn.microsoft.com/en-us/microsoft-edge/devtools/network/reference)) |
| **Firefox** | Account icon in the toolbar, **Create a New Profile** (some versions: **Profiles**, **New profile**; if you see neither, type `about:profiles` in the address bar) ([Mozilla's steps](https://support.mozilla.org/en-US/kb/profile-management)) | `Ctrl+Shift+E`, or `Cmd+Option+E` on a Mac ([Mozilla](https://source.firefox.dev/docs/devtools-user/network_monitor/index.html)) |
| **Safari** 17 or later | Menu **Safari**, **Create Profile** ([Apple's steps](https://support.apple.com/en-us/105100)) | First turn them on: **Safari**, **Settings**, **Advanced**, **Show features for web developers** ([Apple](https://support.apple.com/guide/safari/use-the-developer-tools-in-the-develop-menu-sfri20948/mac)). Then menu **Develop**, **Show Web Inspector** |

Can't make a profile? A private window works too. Write that down, because it changes your numbers: Chrome's Incognito
[blocks third-party cookies](https://support.google.com/chrome/answer/95647), for example.

**Your browser is part of the measurement.** This is what each one does with nothing changed
([source: MDN](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies)):

| Browser | In a normal window |
|---|---|
| Chrome | Doesn't block third-party cookies |
| Edge | Blocks known harmful trackers, and trackers from sites you haven't visited |
| Firefox | Keeps a separate cookie jar for every website, so a third-party cookie can't follow you from one to the next. It also blocks scripts that are on its list of known fingerprinters ([Mozilla](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop)) |
| Safari | Tracking prevention is on, with a similar result for third-party cookies. It also deletes cookies that a script saved, after 7 days without you using the site ([WebKit](https://webkit.org/tracking-prevention/)), so a cookie can fail test 1 here and pass in Chrome |

Also turn off your VPN and any ad blocker that works on the whole computer, or write down that they were on.

Then find the same buttons as in Part 1. In Chrome and Edge they look like the pictures in steps
[1.1](#11-a-clean-setup) and [1.3](#13-who-else-was-contacted). Versions differ a little, so go by the words:

| What you need | Chrome and Edge | Firefox | Safari |
|---|---|---|---|
| The request list | **Network** | **Network** | **Network** |
| Cache off | **Disable cache** | The checkbox that disables the cache | **Ignore Cache** |
| Keep the list off between pages | **Preserve log** or **Keep log**: off | Gear menu, **Persist Logs**: off | **Preserve Log**: off |
| Who each request went to | Right-click a column title, **Domain** | The column **Domain** | The column **Domain** (right-click a title if it's missing) |
| Only third parties | **More filters**, **3rd-party requests** | Type `-domain:` and the site's own domain in the filter box, then check the list yourself | Sort by **Domain** and count |
| Cookies | **Application**, **Cookies** | **Storage**, **Cookies** | **Storage**, **Cookies** |
| Search in all scripts | Three dots of the tools, **Search** (or **More tools**, **Search**) | **Debugger**, then `Ctrl+Shift+F`, or `Cmd+Shift+F` on a Mac | `Cmd+Shift+F` |

Sources: [Chrome's Network panel](https://developer.chrome.com/docs/devtools/network/reference),
[cookies](https://developer.chrome.com/docs/devtools/application/cookies) and
[search](https://developer.chrome.com/docs/devtools/search);
[Edge's Network tool](https://learn.microsoft.com/en-us/microsoft-edge/devtools/network/reference) and
[cookies](https://learn.microsoft.com/en-us/microsoft-edge/devtools/storage/cookies);
Firefox's [request list](https://source.firefox.dev/docs/devtools-user/network_monitor/request_list/index.html),
[toolbar](https://source.firefox.dev/docs/devtools-user/network_monitor/toolbar/index.html),
[storage](https://source.firefox.dev/docs/devtools-user/storage_inspector/index.html) and
[search](https://source.firefox.dev/docs/devtools-user/debugger/how_to/search/index.html);
Safari's [Network tab](https://webkit.org/web-inspector/network-tab/) and
[search](https://webkit.org/web-inspector/web-inspector-interface/). All read on December 25, 2026.

### 2.3 Fix your rules, then don't change them

Write these down before the first visit, and do the same thing on every site:

- Which page you open (the home page is fine), and that you type the address yourself.
- How long you wait before you count. A real page keeps loading things, so pick a time, such as 20 seconds after you press
  **Enter**, and use a clock.
- That you don't scroll and don't click.
- What you do with a cookie banner. The simplest rule: leave it alone, and write down that it was there.
  Your numbers then show what the site does before anybody has agreed to anything.

### 2.4 Count the requests

Do this for each site:

1. Open a new, empty tab in the new profile. Open the developer tools and **Network**, and turn the cache off.
2. Type the site's address and press **Enter**. Wait your fixed time.
3. Write down the date and time, the total number of requests, and the number of third-party requests.
4. Sort by **Domain**. Count the different third-party domains. `cdn.shop.example` and `img.shop.example` count as one,
   because they're both under `shop.example`, the part that somebody registers. Some endings have two parts: for
   `cdn.shop.co.uk` it's `shop.co.uk`.
5. Load the page two more times and count again. Write down the lowest and the highest.

> **Hint:** the filter is a first pass. Read the domains yourself. A big company often has a second domain just for its
> pictures, so the browser calls it third party even though it's the same company.

### 2.5 Who is behind the domains?

Take the 10 third-party domains with the most requests on each site (or all of them, if there are fewer), and look up the
owner in **Tracker Radar**, a public list that DuckDuckGo makes. Put the domain in place of `DOMAIN` in this address,
without the parts in front (for `cdn.shop.example` that's `shop.example`):

```
https://github.com/duckduckgo/tracker-radar/blob/main/domains/US/DOMAIN.json
```

In the file, look for `owner` and its `displayName`. `categories` says what the domain has been seen doing.

- GitHub says the file is too big to show? Click **View raw**. The owner is in the first lines.
- `owner` is empty (`{}`)? Write "owner not listed".
- The page doesn't exist? Then the domain isn't on that list: write "not on the list". Don't guess.

Then count the companies.

> **Hint:** want to check for an alias like the one in step 1.9? Look for a name under the site's own domain that sounds
> like counting (`stats`, `metrics`, `data`) and run `nslookup` with that name in a terminal, on your computer and not in
> the lab. (No `nslookup` on your Linux? Use `getent hosts` and the name, as in step 1.9.) If the answer names another
> company, you found an alias. Look that name up too: it can be a tracker, or just the company that hosts the site's
> files. It's a normal DNS question, the same one your browser asked.

### 2.6 Can the cookies work as an ID?

1. After the visits, open the cookie table for the site. If there's more than one address under **Cookies**, go through all
   of them, and count a cookie only once, even if it's in two tables. (Firefox has a table for each address.)
2. Write down how many cookies there are, and how many have a **Domain** that isn't the site's.
3. Pick up to five that look like an ID, at least one of them with the site's own domain. Run the four tests from step
   [1.6](#16-cookies-whose-how-long-and-is-it-an-id). For test 3, write down the first 4 characters now, and look at the
   cookie again after the visit in step 2.7.
4. For test 4, make a **second** new profile, visit the site once, and compare. It's a shortcut (the researchers used two
   machines), so say that you used it.

> **Hint:** if one cookie holds several values joined with `.` or `&`, look at the parts one by one. One part can be a date
> and another one an ID.

### 2.7 Look for a fingerprinting script

Load the site one more time with the tools open, and search in all scripts for these words, one at a time:

| Search for | What a script does with it |
|---|---|
| `toDataURL`, `getImageData` | Reads a picture back from a canvas |
| `OfflineAudioContext` | Makes a sound without playing it |
| `UNMASKED_RENDERER_WEBGL` | Asks which graphics card you have |

For each hit, write down the file, its domain and the line. Then look at the code around it (the `{ }` button makes it
readable) and answer:

1. Is the picture ever shown on the page?
2. Is it read back?
3. Is a result sent somewhere, and to whom?

Then give each site one of these: **signs of fingerprinting** (say which ones you saw), **uses a canvas for something else**
(say what), **can't tell**, or **nothing found**.

> **Hint:** "can't tell" is a good answer. Real scripts are often shrunk or scrambled, so there's a lot you can't read. And
> an empty search doesn't mean the site is clean. The word may be hidden.

### 2.8 Turn on blocking, and repeat

Pick one way to block, and use it for all three sites. Start each time with a new profile:

- **Chrome:** **Settings**, **Privacy and security**, **Third-party cookies**, **Block third-party cookies**
  ([Google](https://support.google.com/chrome/answer/95647))
- **Edge:** **Settings**, **Privacy, search, and services**, **Tracking prevention**, **Strict**
  ([Microsoft](https://support.microsoft.com/en-us/edge/learn-about-tracking-prevention-in-microsoft-edge))
- **Firefox:** **Settings**, **Privacy and security**, **Enhanced Tracking Protection**, **Advanced settings**, **Strict**
  ([Mozilla](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop))
- **Safari:** its tracking prevention was on already, so compare with a private window

Visit each site once, with the same rules, and count what **got out**: the third-party requests that were not blocked.
Then open the cookie table and count the cookies with another domain again. Chrome also lists the ones it refused, in yellow
with an **i** in front: don't count those.

> **Hint:** blocking cookies and blocking requests are two different things. Before you count, think about which number
> should change with the way you picked.

### 2.9 Your results

Copy these tables, or open `results.csv` from the lab's folder in a spreadsheet: it's the first one, empty. Save your
copy outside the lab's folder, such as in **Documents**: it's gone if you delete the lab or download it again.

| | Site 1 | Site 2 | Site 3 |
|---|---|---|---|
| Address | | | |
| My guess (1 = the most companies) | | | |
| Date and time | | | |
| Browser and version | | | |
| Setup (profile, cache, VPN, blockers) | | | |
| Waiting time, cookie banner | | | |
| Requests, lowest and highest of 3 visits | | | |
| Third-party requests, lowest and highest | | | |
| Third-party domains, lowest and highest | | | |
| Companies behind the domains I looked up | | | |
| Domains not on the list | | | |
| Cookies, all | | | |
| Cookies with another domain | | | |
| Cookies I tested that pass all four tests | | | |
| Fingerprinting: result and evidence | | | |
| Way of blocking | | | |
| Third-party requests that got out with blocking | | | |
| Cookies with another domain, with blocking | | | |

For each cookie you tested:

| Site | Cookie | Domain | Expires | First 4 characters, length | Test 1 | Test 2 | Test 3 | Test 4 | Can it work as an ID? |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

When you're done, delete the profiles you made. That deletes their cookies too.

### 2.10 What your numbers prove, and what they don't

| You saw | That shows | It does not show |
|---|---|---|
| 40 third-party requests | On that visit, with that browser, your browser asked other servers for 40 things | That the site has 40 trackers. Fonts, pictures and videos count too |
| A higher number on site 1 than on site 2 | Site 1 made your browser contact more, under your rules | That site 1 is worse for your privacy. One request can carry more than fifty others |
| Different numbers on two visits | The page changes from one visit to the next | That you made a mistake |
| A domain owned by an ad company | That company's server got a request from your browser: your IP address, the time, and whatever was in the request | What the company did with it, or that it knows your name |
| A cookie that passes the four tests | It **can** work as an ID | That it's used as one, or what for |
| A script that reads a canvas back | The script took a picture of how your browser draws | Why. The same thing is used against fraud. Or that your number is unique |
| An empty search, or no third parties | You didn't see any from your browser | That there are none. A script can be scrambled, and you only measured what your own browser sent |

And all of it is for one day, one place and one browser. It isn't a statement about "the web", or about what other people
get to see.

## What to hand in

1. **The results table** for your three sites, all rows filled in. "Can't tell" and "not on the list" are answers. An
   empty cell isn't.
2. **The cookie table** for the cookies you tested.
3. **The list of domains** you looked up, with the company behind each one.
4. **A diagram** of one of your sites: the site in the middle, an arrow to each company your browser contacted, and on
   each arrow what you saw go out (a request, a cookie, a number). By hand is fine.
5. **Your evidence for one script** you looked at in step 2.7: the file, its domain, the lines, and what they do. If you found
   nothing on all three sites, say what you searched for and what that does and doesn't tell you.
6. **Short answers**, a few sentences each:
   1. Which of your three sites contacted the most companies? Was your guess right? Would your answer change if you used the
      lowest numbers instead of the highest?
   2. Name one third party that you don't think is a tracker. What did you see that makes you say that?
   3. Pick one cookie that passed the tests. What can the company do with it, and what can't you tell from the table?
   4. What did your blocking change, and what still got out? Why?
   5. Somebody else gets different numbers for the same site. Give two reasons why you can both be right.
   6. Name two ways data about a visit could reach another company that your measurement would not show.

Leave out full cookie values, and don't hand in a HAR file (the browser's export of the whole list): even one without cookies
has every address your browser asked for.

## Stop the lab, and come back later

In the terminal, in the lab's folder:

```
docker compose down
```

**It worked if** every line ends in `Removed`. On Windows and Mac you can then quit Docker Desktop.

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_measurement_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Open `http://localhost:6082` in your browser. The lab starts empty, so check **Disable cache** and add the
   **Domain** column again (step 1.1).

## Troubleshooting

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder. Run `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_measurement_lab` |
| `port is already allocated`, `ports are not available` or `address already in use` | Another program uses port 6082. Open `compose.yaml` in a text editor, change `"127.0.0.1:6082:6080"` to `"127.0.0.1:6092:6080"`, save, run step 4 again, and open `http://localhost:6092` instead |
| `Pool overlaps with other one on this address space` | Another Docker network uses the lab's addresses (`10.20.22.x`). Stop the other Docker project that uses it (`docker compose down` in its folder), then run step 4 again |
| `no space left on device` | Free up disk space (the lab needs about 15 GB while it builds), then run step 4 again |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again. It goes on where it stopped |
| `is unhealthy`, or the page at `http://localhost:6082` doesn't open | Run `docker compose down`, then step 4 again |
| The lab's screen says **Disconnected** or has a **Connect** button | Click **Connect**, or reload the page |
| The lab's browser is gone or looks wrong | Wait five seconds, it opens again by itself. If not, click **Start over** |
| There's no **Application** or **Network** tab in the tools | Click the **»** next to the last tab, or drag the edge between the page and the tools to the left |
| The lab's browser says **Your connection is not private** | The lab's certificate lasts 30 days, and yours has run for longer. Run `docker compose down`, then step 4 again: it makes a new one |
| The request list stays empty | The tools were opened after the page. Load the page again, or start the step over |
| Your numbers in Part 1 are higher than in the guide | It may be the second visit (step 1.5), or the filter is off. Click **Start over** and do the step again |
| Your numbers are lower, or a row says `(disk cache)` | **Disable cache** is off. Check it and start the step over |
| The bottom says `8 / 13` and you expected `13` | The filter **3rd-party requests** is still on |
| The cookie table is empty, but the page has loaded | On a slow computer the table can miss the cookies. Click the round arrow (**Refresh**) at the top left of the table |
| The search finds nothing | Load the page once with the tools open, then search again |
| A check says `FAIL` | Close other heavy programs, run `docker compose down`, then steps 4 and 5 again |

Still stuck? Copy the last command you typed and everything it printed, and send that along with your question. If the lab
doesn't start, add what `docker compose logs` prints. (It can be empty.)

## Removing everything

In the lab's folder, this removes the lab's containers, networks, data and images, and nothing else:

```
docker compose down --volumes --rmi local
```

Then delete the folder `HumanBehaviorsPrivacy_Labs-main` and the file `labs.zip` or `labs.tar.gz` from your home
folder. Docker also keeps a build cache. If you don't use Docker for anything else, `docker builder prune --all`
frees that space, and you can uninstall Docker Desktop like any other app.

## What each file is

| File | What it is |
|---|---|
| `compose.yaml` | The ten containers and the two networks |
| `resolv.conf` | Tells the containers to ask the lab's own DNS server for names |
| `results.csv` | The empty results table of Part 2, for a spreadsheet |
| `images/` | The pictures in this guide |
| `server/Dockerfile` | How the image for the sites, the companies and DNS is built |
| `server/dns.sh`, `server/dnsmasq.conf` | The lab's names, its alias and its certificates |
| `server/server.py` | One program that plays both sites and all five companies |
| `server/pages/` | The web pages and the scripts: `count.js` (analytics), `ad.js` (ads), `check.js` (fingerprint), and the sites' own |
| `browser/Dockerfile` | How the image for the browser and its screen is built |
| `browser/screen.sh`, `browser/desk.py` | Start the screen, open Chrome, and do what the two buttons ask |
| `browser/servers.py` | What the lab's servers received (`received`) |
| `browser/check.py` | The checks of step 5 |
| `browser/blocker/` | The blocker of step 1.9: one list with five names on it |
