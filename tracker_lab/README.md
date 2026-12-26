# The tracker lab

You visit two made-up websites in a real browser. Next to it, a panel shows everything a tracker on those sites
receives about you, as it happens. Then you turn blocking on and see what stops and what still gets through.

**Time:** about 30 minutes the first time (mostly downloads), then 20 minutes for the exercises.

You don't need to know Docker or the command line. Do the steps in order. Every step says what you should see when
it worked. If you see something else, go to [Troubleshooting](#troubleshooting) before you go on.

> The lab's browser is cut off from the internet and can only open the lab's own sites. It never touches the
> browser, cookies or history on your computer. Don't type real passwords or personal information into it.

## Contents

- [What you are building](#what-you-are-building)
- [What you need](#what-you-need)
- [Step 1. Install Docker](#step-1-install-docker): [Windows](#windows), [Mac](#mac), [Linux](#linux)
- [Step 2. Open a terminal and check Docker](#step-2-open-a-terminal-and-check-docker)
- [Step 3. Download the lab](#step-3-download-the-lab)
- [Step 4. Start the lab](#step-4-start-the-lab)
- [Step 5. Check the lab](#step-5-check-the-lab)
- [Step 6. Open the lab's screen](#step-6-open-the-labs-screen)
- [Exercises](#exercises)
- [Stop the lab, and come back later](#stop-the-lab-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [What each file is](#what-each-file-is)

## What you are building

Docker runs small, separate Linux systems called **containers** on your computer. This lab starts six:

| Container | What it does |
|---|---|
| `news` | Site A, `news.example`, a practice news site |
| `shop` | Site B, `shop.example`, a practice shop |
| `tracker` | `tracker.example`, a tracker that both sites use, and the evidence panel |
| `dns` | Turns the lab's names into addresses |
| `browser` | A real Chromium browser and the evidence panel, side by side on one screen |
| `view` | Shows that screen in your own web browser, at `http://localhost:6080`, on your computer only |

The first five are on a closed network with no way to your home network or the internet.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux. If you can't or don't want to put Docker on your computer, make a free Linux virtual
  machine with [VM_SETUP.md](../VM_SETUP.md) first and do the lab in there.
- 8 GB of memory or more, and 15 GB of free disk space.
- Internet for steps 1 to 4 (more than 1 GB of downloads). After that the lab runs offline.
- On Windows: an administrator's password once, if WSL 2 (the part of Windows that Docker runs on) was never turned on.

Everything here is free for personal and classroom use.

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
   PowerShell**, choose **Run as administrator** and click **Yes**. Type `wsl --install --no-distribution` if it's
   missing, or `wsl --update` if it's old, and press **Enter**. Wait until it is done, restart the computer, and do
   number 6 again.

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
cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_lab
```
```
ls
```

**It worked if** the list has `browser`, `compose.yaml`, `images`, `README.md`, `resolv.conf` and `server`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_lab` line again first.

## Step 4. Start the lab

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It can take 5 to 20 minutes, depending on your internet, and
prints a lot of text. Leave the window open and wait for the prompt to come back.

**It worked if** the last lines say **Healthy** for all six containers (`tracker-lab-dns-1`, `news-1`, `shop-1`,
`tracker-1`, `browser-1`, `view-1`) and there is no line with `Error`.

![The end of the start command in a terminal: the images are Built, the networks are Created, and all six tracker-lab containers say Healthy](images/01-lab-started.png)

## Step 5. Check the lab

```
docker compose exec browser check
```

This takes about a minute. It clicks through the lab by itself and tests that the lab is cut off.

**It worked if** you see this:

```
== the lab works (watch the lab's screen: the browser drives itself)
PASS  metrics.news.example is another name for tracker.example
PASS  one tracker cookie follows the browser across two sites
PASS  the pixel reports the button press, and the click ID lands in the shop's own cookie
PASS  the fingerprint stays the same after the cookies are cleared
PASS  with only third-party cookies blocked, the tracker is still asked but gets no ID back
PASS  with blocking on, tracker.example gets nothing, but the CNAME and the click ID get through
== the lab is cut off
PASS  the lab's browser cannot reach the internet
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab's browser has no route out
all checks passed
```

![The check in a terminal: ten lines that start with PASS, and the last line says all checks passed](images/02-check-passed.png)

The check starts the lab over when it is done, so don't run it in the middle of an exercise.

## Step 6. Open the lab's screen

1. Open the web browser you normally use (Chrome, Edge, Firefox or Safari).
2. Click the address bar at the top, type `http://localhost:6080` and press **Enter**. Type the `http://` too.
3. Make the window as big as you can.

**It worked if** you see two windows inside the page:

- **Left:** the lab's browser, on a page called **Practice sites** with four boxes. This is the one you browse with.
- **Right:** the dark **Evidence panel**. It shows what the tracker received, newest at the bottom (scroll up for
  older lines), and at the very bottom the cookies in the lab's browser right now.

![The lab's screen when it first opens: on the left the lab's browser with the four boxes under Practice sites, on the right the dark Evidence panel with No requests yet and no cookies](images/03-lab-screen.png)

The parts of the panel: **1** the buttons, **2** what the tracker received, **3** the cookies in the lab's browser.

![The Evidence panel with three numbered boxes: 1 around the row of four buttons, 2 around the large area that says No requests yet, 3 around Cookies in the browser now at the bottom](images/04-panel-parts.png)

The panel has four buttons:

| Button | What it does |
|---|---|
| **Practice sites** | Takes the lab's browser back to the page with the four boxes |
| **Clear cookies** | Deletes the cookies in the lab's browser |
| **Turn blocking on** / **off** | Starts over with a new browser that blocks third-party cookies and has a blocker with `tracker.example` on its list, or without them |
| **Start over** | A new browser and an empty panel |

**Start over** and the blocking button close both windows. They come back in a few seconds.

## Exercises

Your IDs will be different from the ones here, because the tracker makes up new ones. What matters is which ones match.

### 1. One cookie, two sites

1. Click **Start over** and wait for both windows to come back.
2. On the left, click **Site A: news.example**.
3. In the panel, find the `tracker.example GET /pixel.gif` box. Write down the ID next to **Cookie set**.
4. Click **Practice sites**, then click **Site B: shop.example**.
5. Look at the newest `tracker.example` box, and its **Cookie received** line.

**Expected:** on Site A, **Cookie received** is `none` and **Cookie set** is an ID such as `uid=4de1f9ea`. On Site B,
**Cookie received** is that same ID, marked **same ID**.

The ID the tracker set on Site A (**1**) comes back to it from Site B (**2**):

![The panel after both sites. 1: on news.example, Cookie set is uid=784c3dbf. 2: on shop.example, Cookie received is uid=784c3dbf, marked same ID](images/05-same-id-on-both-sites.png)

**What it means:** the two sites share nothing with each other. But both load an invisible image from the same
tracker, and your browser sends the tracker its cookie each time. So the tracker knows it was you on both.

### 2. The pixel and the click ID

1. Click **Start over** and wait for both windows.
2. Click **An article on news.example**.
3. Click the button **Email me the migraine guide**, and look at the newest box in the panel.
4. On the left, click the practice ad, **A softer desk lamp**.
5. Look at the address bar of the lab's browser, then at **Cookies in the browser now**.

**Expected:** after step 3 the panel shows **Event** `Button press`, **Button text** `Email me the migraine guide` and
**Page title** `Living with migraines`. After step 4 the address ends in something like `?clickid=33b0afd7cb`, and the
cookie list has `shop.example _clickid=` with that same value.

After step 3, the button (**1**) and the box it made in the panel (**2**):

![The article with the button Email me the migraine guide marked 1, and the newest tracker.example box marked 2: Event Button press, Button text Email me the migraine guide, Page title Living with migraines](images/06-button-press.png)

After step 4, the click ID in the address (**1**) and in the shop's cookie (**2**):

![The shop's page after the ad. 1: the address bar says shop.example/offer?clickid=566f9faa61. 2: the cookie list says shop.example _clickid=566f9faa61](images/07-click-id.png)

**What it means:** you never typed anything, and the tracker still got a health topic tied to your ID. And the ad
link carried its own ID over to the shop, which saved it in its own cookie.

### 3. The fingerprint

1. Click **Start over** and wait for both windows.
2. Click **Site A: news.example**, so the tracker gives you a cookie.
3. Click **Practice sites**, then click **The browser readout**.
4. In the panel, scroll to the bottom of the newest box and write down the **Value**. Read the list above it too:
   that's what the page could read from the browser without asking.
5. Click **Clear cookies**. The cookie list at the bottom now says `none`.
6. Reload the page: click the round arrow left of the lab browser's address bar.
7. Look at the newest box again.

**Expected:** **Cookie received** is `none`, but the **Value** is the same as before, marked **same value**.

Before clearing the cookies, the tracker gets your ID (**1**) and the value (**2**). After it, no ID (**3**), but the
same value (**4**):

![The newest box before and after clearing the cookies. Before: 1, Cookie received has an ID, and 2, the Value is 4815cfa8443efe2b. After: 3, Cookie received is none, and 4, the Value is still 4815cfa8443efe2b, marked same value](images/08-same-fingerprint.png)

**What it means:** clearing cookies deletes the ID the tracker gave you. It doesn't change what your browser looks
like, so the tracker can still recognize it.

### 4. Turn blocking on

1. Click **Turn blocking on** and wait for both windows. The button now says **Turn blocking off**.
2. Click **Site A: news.example** and look at the panel.
3. Click **Practice sites**, then **Site B: shop.example**.
4. Click **Practice sites**, then **An article on news.example**, then **Email me the migraine guide**, then the ad.
5. Read the whole panel from the top, then the cookie list.

**Expected:** there is no `tracker.example` box anywhere, and Site B says `Nothing reached the tracker`. But both
pages on Site A still have a `metrics.news.example` box, marked **the same tracker, by CNAME**, and the cookie list
still has `shop.example _clickid=`.

Blocking is on (**1**), and nothing reaches the tracker from Site B (**3**). What still gets through: the tracker's
other name on Site A (**2** and **4**) and the click ID (**5**):

![The whole panel with blocking on. 1: the button says Turn blocking off. 2 and 4: both pages on news.example have a metrics.news.example box, the same tracker by CNAME. 3: under shop.example it says Nothing reached the tracker. 5: the cookie list has shop.example _clickid=673f1c7087](images/09-blocking-on.png)

**What it means:** the blocker stops the name on its list. `metrics.news.example` is a name that belongs to the news
site but points to the tracker's server, so it isn't on the list. And the click ID is in the link itself, so it isn't
a third-party request at all. Blocking helps a lot, but it doesn't stop everything.

## Stop the lab, and come back later

In the terminal, in the lab's folder:

```
docker compose down
```

**It worked if** every line ends in `Removed`. On Windows and Mac you can then quit Docker Desktop.

![The stop command in a terminal: all six containers and both networks say Removed](images/10-lab-stopped.png)

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Open `http://localhost:6080` in your browser.

## Troubleshooting

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder. Run `cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_lab` |
| `port is already allocated` or `address already in use` | Another program uses port 6080. Open `compose.yaml` in a text editor, change `"127.0.0.1:6080:6080"` to `"127.0.0.1:6081:6080"`, save, run step 4 again, and open `http://localhost:6081` instead |
| `Pool overlaps with other one on this address space` | Another Docker network uses the lab's addresses (`10.20.2.x`). Stop the other Docker project that uses it (`docker compose down` in its folder), then run step 4 again |
| `no space left on device` | Free up disk space (the lab needs about 15 GB while it builds), then run step 4 again |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again. It goes on where it stopped |
| `is unhealthy`, or the page at `http://localhost:6080` doesn't open | Run `docker compose down`, then step 4 again |
| The lab's screen says **Disconnected** or has a **Connect** button | Click **Connect**, or reload the page |
| A window in the lab is gone or looks wrong | Wait five seconds, it opens again by itself. If not, click **Start over** |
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
| `compose.yaml` | The six containers and the two networks |
| `resolv.conf` | Tells the containers to ask the lab's own DNS server for names |
| `server/Dockerfile` | How the image for the sites, the tracker and DNS is built |
| `server/dns.sh`, `server/dnsmasq.conf` | The lab's names and its certificates |
| `server/site.py` | The two practice sites |
| `server/tracker.py` | The tracker and the evidence panel's data |
| `server/web.py` | The small web server they share |
| `server/pages/` | The web pages, the pixel script (`pixel.js`) and the fingerprint script (`readout.js`) |
| `browser/Dockerfile` | How the image for the browser and its screen is built |
| `browser/screen.sh`, `browser/desk.py` | Start the screen, open the two windows, and do what the panel's buttons ask |
| `browser/check.py` | The checks of step 5 |
| `browser/blocker/` | The blocker of exercise 4: one list with one name on it |
| `images/` | The pictures in this guide |
