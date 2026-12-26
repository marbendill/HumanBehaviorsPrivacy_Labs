# The network observer lab

Whoever runs the Wi-Fi you're on, or your internet provider, can see your packets go by. What can they read in them? In this lab
you find out with Wireshark, on your own traffic: first a visit with no protection, then the same visit with HTTPS, then with
encrypted DNS. After that you do it with a real website of your own choice, and with Tor.

**Time:** about 30 minutes to set up the first time (mostly waiting), 60 minutes for Part 1, and
about 3 to 4 hours for Part 2.

You don't need to know Wireshark, Docker or the command line. Do the steps in order. Every step says what you should
see when it worked. If you see something else, go to [Troubleshooting](#troubleshooting) before you go on.

> **The one rule: you only capture your own traffic, on your own computer or in your own virtual machine.** Never other
> people's. In Part 1 everything happens inside a closed practice network with made-up data. In Part 2 you capture your own visits, and
> [the rules](#the-rules) there come first.

## Contents

- [What you do and learn](#what-you-do-and-learn)
- [What you need](#what-you-need)
- [Step 1. Install Docker](#step-1-install-docker): [Windows](#windows), [Mac](#mac), [Linux](#linux),
  or [a virtual machine](#or-use-a-virtual-machine)
- [Step 2. Open a terminal and check Docker](#step-2-open-a-terminal-and-check-docker)
- [Step 3. Download the lab](#step-3-download-the-lab)
- [Step 4. Start the lab](#step-4-start-the-lab)
- [Step 5. Check the lab](#step-5-check-the-lab)
- [Step 6. Open the lab's screen](#step-6-open-the-labs-screen)
- [Part 1. The library, step by step](#part-1-the-library-step-by-step)
- [Part 2. Your own traffic](#part-2-your-own-traffic)
- [Stop the lab, and come back later](#stop-the-lab-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [What each file is](#what-each-file-is)
- [Where the facts come from](#where-the-facts-come-from)

## What you do and learn

By the end you can:

- capture your own traffic in Wireshark, and find the packets that matter with a filter
- say what somebody on the network reads when you use plain HTTP, HTTPS, encrypted DNS or Tor
- tell "it isn't there" from "I didn't look in the right place"
- write down what your result doesn't prove

In this guide, the **observer** is anybody who can see your packets go by between your computer and the website. They don't touch your computer.

Docker runs small, separate Linux systems called **containers** on your computer. This lab starts five:

| Container | Address | What it does |
|---|---|---|
| `desk` | `10.20.15.10` | The lab's computer: a real Chromium browser and a real Wireshark, next to each other on one screen. This is "your" computer in Part 1 |
| `resolver` | `10.20.15.20` | `dns.example`, a server that turns names into addresses |
| `library` | `10.20.15.30` | `library.example`, the website of a made-up library called Pebble Lane |
| `updates` | `10.20.15.40` | `updates.example`, a server that a small background program talks to in step 7 |
| `view` | | Shows the desk's screen in your own web browser, at `http://localhost:6085`, on your computer only |

The first four are on a closed network with no way to your home network or the internet.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux.
- 8 GB of memory or more, and 15 GB of free disk space for Part 1. The lab itself takes about 6 GB of that.
- Internet for steps 1 to 4 (about 0.6 GB for the lab, plus Docker itself). After that Part 1 runs offline.
- On Windows: an administrator's password once, if WSL 2 (the part of Windows that Docker runs on) was never turned on.
- For Part 2: internet, and a virtual machine. [VM_SETUP.md](../VM_SETUP.md) says what that needs. You can do Part 1 in it too.

Everything here is free for personal and classroom use.

**What it was tried on:** Part 1 was tried on a Mac with Apple silicon, both with its own kind of processor (arm64) and with the
kind most Windows computers have (amd64, emulated). It was not tried on a Windows computer. The Windows steps follow Docker's
own guide as it was on December 25, 2026. For Part 2 we tried installing Wireshark, capturing without `sudo`, and installing Tor Browser and
checking its signature, in a Debian virtual machine. **We did not make the visits of Part 2 to a real site
ourselves, and we did not capture any Tor traffic**: Tor Browser couldn't connect from our network. The filters and the Firefox
settings of Part 2 were tried on practice traffic in closed test networks, not on a real site.

## Step 1. Install Docker

Already have Docker? Go to [step 2](#step-2-open-a-terminal-and-check-docker).

### Windows

These steps follow [Docker's guide for Windows](https://docs.docker.com/desktop/setup/install/windows-install/).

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
   PowerShell**, choose **Run as administrator** and click **Yes**. Type `wsl --install --no-distribution` if it's missing, or
   `wsl --update` if it's old, and press **Enter**. Wait until it is done, restart the computer, and do number 6 again.

**It worked if** the bottom left corner of the Docker Desktop window says **Engine running**.

### Mac

These steps follow [Docker's guide for Mac](https://docs.docker.com/desktop/setup/install/mac-install/).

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

A virtual machine is a separate computer that runs in a window on yours. Use one if you can't or don't want to put
Docker on your own computer. Count on 1 to 2 hours extra the first time. Follow [VM_SETUP.md](../VM_SETUP.md) to the end of
its step 7. That installs Docker, checks it and downloads the labs, so you can skip steps 1, 2 and 3 here. Then do everything
from [step 4](#step-4-start-the-lab) on **inside the virtual machine**, as on Linux.

What is different for this lab:

- Run the setup script with `--wireshark` at the end. Part 2 needs it.
- Before step 4, open a terminal in the virtual machine and run `cd ~/HumanBehaviorsPrivacy_Labs-main/network_observer_lab`
- The address `http://localhost:6085` works in the virtual machine's own Firefox, not in the browser on your computer.
- Make the virtual machine's window as big as you can. The lab's screen shows two windows next to each other.

You need a virtual machine for Part 2 anyway, so doing the whole lab in it is a good choice.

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

**It worked if** the first one prints a **Client** part and a **Server** part, with **28** or higher as the server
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
cd ~/HumanBehaviorsPrivacy_Labs-main/network_observer_lab
```
```
ls
```

**It worked if** the list has `compose.yaml`, `desk`, `images`, `net`, `README.md` and `resolv.conf`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/network_observer_lab` line again first.

## Step 4. Start the lab

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It compiles Wireshark from its makers' source code, so it takes a while: 6 to 7 minutes
on the Mac we tried it on, and 20 minutes or more on a slower computer.
Leave the window open and wait for the prompt to come back. It prints a lot of text.

**It worked if** the last lines say **Healthy** for all five containers (`network-observer-lab-resolver-1`, `library-1`, `updates-1`,
`desk-1` and `view-1`) and there is no line with `Error`.

![The end of docker compose up in the terminal: the five containers of the lab, each with the word Healthy.](images/01-lab-started.png)

## Step 5. Check the lab

```
docker compose exec desk check
```

This takes about a minute. It makes the visits of Part 1 by itself, compares each capture with what this guide says, and tests that the
lab is cut off.

**It worked if** you see this:

```
== the lab is ready
PASS  Wireshark is version 5.0.1
PASS  only Wireshark's helper dumpcap may capture
== the lab works (watch the lab's screen: the browser drives itself)
PASS  the library gives the same page over HTTP and HTTPS
PASS  plain HTTP: the search, the name and the card number can be read
PASS  HTTPS: none of that can be read
PASS  HTTPS: the lookup and the site's name can still be read
PASS  another page in the same browser: no new lookup
PASS  two encrypted pages can be told apart by their sizes
PASS  encrypted DNS: the library's lookup is gone, its name in the Client Hello is not
== the lab is cut off
PASS  the lab cannot reach the internet
PASS  the lab cannot reach the computer that runs Docker
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab has no route out
all checks passed
```

![The output of the check in the terminal: fourteen PASS lines and the line all checks passed.](images/02-check-passed.png)

The check closes both windows of the lab's screen, and they come back as new. So don't run it in the middle of an exercise.

## Step 6. Open the lab's screen

1. Open the web browser you normally use (Chrome, Edge, Firefox or Safari).
2. Click the address bar at the top, type `http://localhost:6085` and press **Enter**. Type the `http://` too.
3. Make the window as big as you can.

**It worked if** you see two windows inside the page: **1** Wireshark, and **2** the lab's browser.

![The lab's screen the first time. Box 1 is Wireshark on the left, with eth0 in its list of interfaces. Box 2 is the lab's browser on the right, with the page A fresh browser.](images/03-first-screen.png)

Good to know:

- **Close a window and it comes back as new.** Click the **X** in its top right corner and wait a few seconds. That's how you get a fresh browser
  that remembers nothing, and it also helps if a window looks wrong.
- Type everything in. Copy and paste doesn't go straight from your computer into the lab's screen.
- We made Wireshark a bit simpler here: two panes instead of three, and only the one network connection that matters. The browser's own background
  traffic is switched off. On a normal computer you see a lot more, as you'll find in Part 2.
- Your captures aren't kept when you stop the lab. Write down what you find.
- The library's certificate is made on your computer when the lab starts, and only this browser trusts it.

## Part 1. The library, step by step

Pebble Lane Library is made up. So is the visitor, Ada Sample, and so is the card number `5550142`. You make the same visit
every time and only change the protection. If something is gone from the capture, you know why.

Every step uses the same method: **start a capture, do one thing, stop it, filter, read.**

### 1. Your first capture

1. In Wireshark, find the list of network interfaces. An interface is a network connection your computer has. This one has one, `eth0`.
2. Double-click **eth0**. Wireshark is recording now.
3. In the browser on the right, click the address bar, type `http://library.example/` and press **Enter**. Type the `http://` too.
4. Watch the packets run in on the left. Then click the **red square** in Wireshark's toolbar to stop.

**You should see** 14 to 20 packets for one small page. The top pane has one line for each packet: the time, who sent
it, who gets it, the protocol, the length and a short summary. The lower pane shows the packet you click on, layer by layer.

![Wireshark after the first visit, with fourteen packets. Box 1 is the red stop button, box 2 the list of packets, box 3 the layers of the packet that is clicked.](images/04-first-capture.png)

`10.20.15.10` is your computer, `10.20.15.20` is the resolver and `10.20.15.30` is the library.

**What it means:** even one small page takes a lot of packets. Nobody reads them all. You use a filter.

### 2. Filters

1. Click the bar that says **Apply a display filter**, type `dns` and press **Enter**.
2. Now type `htpp` instead, with the typo, and press **Enter**.
3. Type `http` and press **Enter**.
4. Click the **X** at the right end of the filter bar. All packets are back.

**You should see** four rows for `dns`: two questions and two answers. One answer has the library's address, `A 10.20.15.30`.
With the typo the bar turns red and the list doesn't change. `http` gives two rows: the browser asks for the page (`GET /`), the
server answers (`200 OK`).

![The filter dns in Wireshark's green filter bar, and four rows: two questions for library.example and two answers. A box marks the answer with the address 10.20.15.30.](images/05-dns-filter.png)

**What it means:** before your browser can open a site, it asks a **resolver** for the site's address. That's DNS, like a phone book. One of
the two questions says `HTTPS`. Here that's only a type of DNS question. It isn't encrypted: you're reading it.

A display filter only hides packets. They're still in the capture. So before you say something isn't there, clear the filter and look again.

### 3. Plain HTTP: the observer reads the page

1. Close the browser with the **X** in its top right corner, and wait until **A fresh browser** is there. It remembers nothing.
2. In Wireshark, make sure the filter bar is empty, and click the **blue shark fin** at the left end of the toolbar. That starts a
   new capture and throws the old one away.
3. In the browser, open `http://library.example/`.
4. In the library's search box type `cannot sleep at night` and click **Search**.
5. Type the name `Ada Sample` and the card number `5550142`, and click **Hold it for me**.
6. Stop the capture (red square) and filter on `http`.

**You should see** six rows: three requests and three answers. The third row has your search in it, word for word:
`GET /search?q=cannot+sleep+at+night`.

7. Click the third row. In the lower pane, click the little arrow in front of **Hypertext Transfer Protocol**. Find **User-Agent**,
   **Accept-Language** and **Cookie**.

![Six HTTP rows in Wireshark. The third is clicked: its row holds the search cannot+sleep+at+night, and in the lower pane User-Agent, Accept-Language and Cookie are marked.](images/06-http-search.png)

8. Right-click the fifth row (`POST /hold`), and choose **Follow**, then **HTTP Stream**.

![The menu after a right-click on the POST row, with Follow open and HTTP Stream marked.](images/07-follow-menu.png)

**You should see** the whole conversation in one window. Red is what the browser sent, blue is what the library sent back.
The last red line is `name=Ada+Sample&card=5550142`. A few lines up, **Referer** has the whole search in it again.

![The window Follow HTTP Stream. Marked are the Referer line with the search, and the last red line with the name Ada Sample and the card number.](images/08-http-stream.png)

9. Click **Close**. Filter on `frame contains "sleep"`, with the quotes.

**You should see** three packets: the search, its answer and the form. Remember that number.

![The filter frame contains sleep, with three rows: the search, its answer and the form.](images/09-http-sleep.png)

**What it means:** with plain HTTP the observer reads everything. In this one request there's a name, a card number and the fact that this person
can't sleep. Nobody had to put that together. The browser sent it that way.

### 4. HTTPS: what's left

HTTPS is the same HTTP inside an encrypted connection. The encryption is called TLS.

1. Close the browser with its **X** and wait until it's back. Start a new capture (blue fin).
2. Make the same visit, but type `https://library.example/` this time. Same search, same name, same card.
3. Stop the capture. Filter on `http`, then on `frame contains "sleep"`.

**You should see** zero rows, both times.

![After the HTTPS visit: the filter frame contains sleep shows an empty list. The library's page in the browser says the book is on hold.](images/10-https-nothing.png)

4. Did the library get it at all? Ask the server itself. In your terminal, in the lab's folder:

   ```
   docker compose exec library tail -n 3 /log/requests.txt
   ```

**You should see** these three lines. It all got there, and nobody on the way could read it.

```
https GET /
https GET /search?q=cannot+sleep+at+night
https POST /hold name=Ada+Sample&card=5550142
```

5. Back in Wireshark, filter on `frame contains "library"`.

**You should see** seven packets: four DNS rows, and three that say **Client Hello (SNI=library.example)**. (Now and then there
is an eighth, a black row that says `Destination unreachable`. That's only your computer saying that a DNS answer came too late.)

![The filter frame contains library after the HTTPS visit: four DNS rows, and three rows with Client Hello and the name library.example.](images/11-https-name.png)

6. Filter on `tls` and look at the **Time** column.

**You should see** three bursts: the page, then a gap while you typed, the search, another gap, and the form. Your gaps are different from ours.

![The filter tls. Three boxes mark three groups of rows, with gaps between their times.](images/12-https-times.png)

**What it means:** the page is gone from the observer's view. That's a big win. But the lookup before the page isn't encrypted, and neither is the site's
name in the **Client Hello**, the first message of a TLS connection. The browser puts the name there because many sites can share one address, and
the server has to know which one you want. The addresses and the times are readable too.

### 5. Sizes

1. Clear the filter and start a new capture.
2. In the browser, open these four addresses, one after the other. Wait for each page before you type the next:
   `https://library.example/books/naps`, then `https://library.example/books/stars`, then both again in the same order.
3. Stop the capture. In Wireshark's menu, click **Statistics**, then **Conversations**. A window opens. Click its **TCP** tab.
4. Click the head of the column **Stream ID**, so the rows are in the order you opened the pages.

**You should see** four rows with about 7 kB, 35 kB, 7 kB and 35 kB in the column **Bytes**.

![The Conversations window with its TCP tab: four rows. The sizes in the column Bytes are small, large, small, large.](images/13-conversations.png)

**What it means:** you can't read either page, but you can tell them apart, and see that the same two came up again. The pages are public, so an
observer could open them too and compare the sizes.

**What it doesn't prove:** that this works on any real site. One of these pages was made heavy on purpose, nothing else loads with it, and
nothing is kept from before. A real site is a lot messier.

### 6. Encrypted DNS: one more thing goes

1. Click **Close** in the **Conversations** window. Then close the browser with its **X** and wait until it's back.
2. In the browser, open `chrome://settings/security` and scroll down to **Use secure DNS**.

**You should see** that it's already on, with **OS default (when available)**. It was on the whole time, and you still read every lookup. A switch that is
on doesn't tell you that your lookups are encrypted.

3. Start a new capture first, so you don't miss anything.
4. In the browser, open the list under **Select DNS provider** and choose **Add custom DNS service provider**. Type
   `https://dns.example/dns-query` and press **Tab**. That's the lab's own resolver.

![The browser's security settings: Use secure DNS is on, box 1 is the list Select DNS provider with Add custom DNS service provider picked, box 2 the address of the lab's resolver.](images/14-secure-dns.png)

5. Open `https://library.example/` in the same tab, and make the same visit again: search, name, card.
6. Stop the capture, and filter on `dns`.

**You should see** rows for one name only: `dns.example`, the resolver itself. The browser has to find the resolver before it can ask it
anything. The library isn't on the list.

![The filter dns after the visit with encrypted DNS: every row is about dns.example, none about library.example.](images/15-encrypted-dns-names.png)

7. Filter on `frame contains "library"`.

**You should see** three packets where you had seven before, all of them Client Hellos. The site's name is still in every one.

8. Filter on `tls.handshake.type == 1`.

**You should see** those three again, and Client Hellos with `SNI=dns.example`. The observer now also knows which resolver you picked.

![The filter for Client Hellos after the visit with encrypted DNS: rows with the name dns.example, and three with library.example.](images/16-encrypted-dns-hellos.png)

**What it means:** the site's name was readable in two places, the lookup and the Client Hello. You got rid of one. Your resolver
still sees every lookup, so you're hiding them from the network and trusting whoever runs the resolver.

### 7. Two mistakes to avoid

**A name your browser remembers**

1. Close the browser with its **X** and wait until it's back. Start a new capture, open `https://library.example/`, stop, and filter on `dns`.
   Four rows.
2. Don't close the browser. Clear the filter, start a new capture, open the same page again, stop, and filter on `dns`.

**You should see** zero rows. You didn't switch on encrypted DNS. The browser remembered the answer and never asked. Filter on
`tls.handshake.type == 1` and you see one Client Hello: you did go to the site.

![The second visit in the same browser: the filter dns shows an empty list, although the library's page is open.](images/17-remembered-name.png)

**Traffic you didn't make**

3. Clear the filter and start a new capture. In your terminal, run this and take your hands off the lab:

   ```
   docker compose exec desk background
   ```

4. When it says it's done, stop the capture and filter on `dns`.

**You should see** lookups for `updates.example`, although you didn't open anything. A small program did, and every computer has a lot of those.

![The filter dns while nobody touched the lab: lookups for updates.example, every four seconds.](images/18-background-traffic.png)

5. Filter it out: `!(ip.addr == 10.20.15.40) and !dns and ip`

**You should see** an empty list.

**What it means:** zero rows can mean encrypted, or remembered, or a filter you forgot. And rows can be from a program and not from you. So start with a
fresh browser each time, and capture a quiet minute first to see what's normal.

### 8. The table

| What the observer can read | Plain HTTP | HTTPS | HTTPS and encrypted DNS |
|---|---|---|---|
| The lookup of the site | yes | yes | no |
| The site's name in a Client Hello | there is none, it's in the request | yes | yes |
| The page, the search, the form, the cookie | yes | no | no |
| The site's address | yes | yes | yes |
| Sizes and times | yes | yes | yes |
| Which resolver you picked | yes, its address | yes, its address | yes, its name too |

**What it doesn't prove:** this was one small site in a closed lab, captured on the computer itself. Its server doesn't have
**Encrypted Client Hello**, a newer standard that can hide the site's name in the handshake. And Tor isn't in the table, because the lab can't
reach the internet. In Part 2 you fill in a table of your own.

## Part 2. Your own traffic

Now you do it for real: one website you pick, four ways, and your own table. Nothing in Part 1 tells you what comes out,
because a real site behaves differently from the small library.

### The rules

- **Capture only your own traffic, on your own computer or in your own virtual machine.** Never capture on a computer that
  isn't yours, and never try to record what other people on a network are doing. In many places that's against the
  law. Wireshark's own guide starts with the same question:
  [are you allowed to do this?](https://wiki.wireshark.org/CaptureSetup)
- **Check the rules of the network you're on before you use Tor.** Some schools and employers don't allow it, and
  whoever runs the network can see that you use it. If it isn't allowed, or you don't know, do that part at home, or
  leave it out and say so.
- **Don't sign in anywhere and don't type anything personal** while you capture.
- **Never hand in, upload or share a capture file.** It holds your addresses and everything your computer did in that time.
  You hand in what you wrote down. Delete the files when you're done.

### Step 1. Get your virtual machine ready

Do this part in a fresh virtual machine, also if you did Part 1 on your own computer. Three reasons: your mail, chats
and synced files don't run there, so they don't end up in your capture. Nobody else uses it. And when you're done you
delete it, and the captures with it.

1. Follow [VM_SETUP.md](../VM_SETUP.md) to the end of its step 7. In its step 6, use the line for the network lab. It installs Wireshark too:

   ```
   bash ~/HumanBehaviorsPrivacy_Labs-main/vm_setup.sh --wireshark
   ```

   You already ran the script without `--wireshark`? Run it again with it. That's safe.
2. **It worked if** two of the lines say `PASS  Wireshark` and a version, and `PASS  student may capture without being root`.
3. You ran the script again just now? Then restart the virtual machine once more: `sudo reboot`. Your right to capture only counts
   after a restart.
4. Leave the virtual machine's network the way the VM app set it up. Don't change it to **Bridged**: that puts it right on the network you share
   with others.
5. If you did Part 1 in this virtual machine, stop that lab first: `docker compose down` in its folder.
6. Open **Wireshark** from the **Applications** menu, as your normal user, never with `sudo`. Double-click the interface where the line
   moves. Its name typically starts with `en`, such as `enp0s3`. Don't pick `any`, `lo` or `docker0`. Not sure? In a terminal,
   `ip -br link` lists the names.

**It worked if** packets run in when you open a page in Firefox.

This Wireshark is an older version (4.4) than the one in Part 1, and it has a third pane at the bottom with the raw bytes. The buttons and
filters are the same. When you start a new capture it asks about the old one: **Continue without Saving** is
fine once you've written down your results.

**No virtual machine?** See [On your own computer](#on-your-own-computer) below.

### Step 2. Pick a site

You need one small public website that gives the same page over HTTP and over HTTPS. Pick one you wouldn't mind telling
anybody about. Then check it in the terminal, with your site's name in place of `example.com`:

```
curl -s -o /dev/null -w '%{http_code}\n' http://example.com/
```
```
curl -s -o /dev/null -w '%{http_code}\n' https://example.com/
```

**It worked if** both print `200`. A `301`, `302` or `308` on the first one means the site sends you on to HTTPS by itself, so you can't
use it here. That's typical today. A `000` means the site didn't answer at all. If you can't find one,
take `example.com`. It worked every time we tried it on December 25, 2026. `www.gnu.org` worked too, but not at every hour of that day.
The page of `example.com` asks people not to use it for tests that run all the time. Your few visits are fine.

Look at the page once and write down **one unusual word** from its text. You're going to search for it.

### Step 3. See what's normal

1. Close everything except Wireshark, Firefox too. Start a capture and take your hands off the keyboard for one minute. Stop.
2. Filter on `dns`, then on `tls.handshake.type == 1`.
3. Write down the names you see. That's traffic you didn't ask for, and it's going to be in every capture you make.

### Step 4. The same visit, four ways

Do this for each setup in the table under it, in that order:

1. Close every Firefox window. Open Firefox again and wait a minute, until it has done its own start-up traffic. A name
   your browser still remembers gives you zero lookups, like in step 7 of Part 1.
2. Set it up as the table says.
3. Open a private window (`Ctrl + Shift + P`), so nothing is saved from before.
4. In Wireshark, start a new capture.
5. In the private window, type the whole address, with `http://` or `https://` in front, and press **Enter**.
6. Wait until the page is there, then ten seconds more. Stop the capture.
7. Go through the [filters](#the-filters), and write down each filter, what you found, and what you looked for and didn't find.

| Setup | What to set | What to open |
|---|---|---|
| **A. Plain HTTP** | Firefox: encrypted DNS **off** (below) | `http://` and your site |
| **B. HTTPS** | The same | `https://` and your site |
| **C. HTTPS and encrypted DNS** | Firefox: encrypted DNS **on** (below) | `https://` and your site |
| **D. Tor** | Tor Browser, see [step 5](#step-5-tor) | `https://` and your site |

**Encrypted DNS in Firefox.** In the address bar, type `about:preferences#dnsOverHttps` and press **Enter**. (By hand: menu, **Settings**,
**Privacy and security**, **DNS over HTTPS**, **Advanced settings**.)

- **Off**, for setups A and B: choose **Off** (**1** in the picture). Don't leave it on **Default**: then Firefox decides for itself.
- **On**, for setup C: choose **Custom** (**2**), leave the tick at **Always warn me if secure DNS isn't available** (**3**), and pick a provider
  from the list. If the list has nothing but **Custom**, leave the box under it empty. Without the tick Firefox may go back to normal lookups and not tell you. Write down the provider the page names. That's your resolver.

![Firefox's settings page DNS over HTTPS. Box 1 is the choice Off, box 2 the choice Custom, box 3 the tick at Always warn me if secure DNS isn't available.](images/19-firefox-dns.png)

In setup C, change the order: start the capture first, then turn encrypted DNS on, then open the private window and the site. That way you don't miss
anything. This is Firefox 153, the one Debian had on December 25, 2026. In
another version the names can be different.

### The filters

Put your own site's name in place of `example.com`, and your own word in place of `documentation`.

| You want to know | Filter, or where to look |
|---|---|
| Is the site looked up in the clear? | `dns.qry.name contains "example.com"` |
| Is the site's name in a Client Hello? | `tls.handshake.extensions_server_name contains "example.com"` |
| Which names are in the Client Hellos at all? | `tls.handshake.type == 1` |
| Does the name stand anywhere else? | `frame contains "example.com"` |
| Can the page be read? | `http`, then right-click a row, **Follow**, **HTTP Stream**, and look for your word |
| Does your word stand anywhere in the clear? | `frame contains "documentation"` |
| Which address did you talk to? | In the lookup's answer, or the **Destination** of the site's Client Hello. Then `ip.addr ==` and that address |
| How much, and when? | **Statistics**, **Conversations**, the **TCP** and the **UDP** tab, and the **Time** column |

**Hints**

- Clear the filter before you say that something isn't there. A filter that was left on hides everything else.
- A page often travels compressed. Then `frame contains` can't find your word even in plain HTTP. **Follow, HTTP Stream**
  unpacks it, so look there too before you write "can't be read".
- `frame contains` with a whole name, such as `"example.com"`, never finds a lookup. DNS doesn't send the dot between the parts of a name. Use the
  `dns.qry.name` filter for lookups.
- If you see `QUIC` instead of `TCP` and `TLS`, that's normal. It's a newer way to send HTTPS, and it runs over UDP.
- If a Client Hello has a name you don't expect, look up "Encrypted Client Hello" before you decide what it
  means. Your site and your browser may both support it. Part 1's lab doesn't.
- In a virtual machine, your lookups can go to an address of the VM app, which passes them on to your real resolver. Write down what you see.
- A real page may load things from other sites. Those have lookups and Client Hellos of their own. Write them down too.
- Zero rows has more than one possible reason. For each zero, write down which reasons you ruled out, and how.

### Step 5. Tor

Tor Browser sends your traffic through at least three servers, called relays, before it goes to the site. Here you check
what is left for somebody on your network to read. The Tor Project has a public list of its relays, and you use it below.

> **We didn't capture this part ourselves.** We installed Tor Browser 16.0.4 in a Debian virtual machine and checked its signature.
> It couldn't connect from our network. The steps after **Connect** come from the Tor Project's pages, as they were on December 25, 2026.

**First: is Tor allowed on the network you're on?** Read [the rules](#the-rules) again. If it isn't, or you're not sure, go to
[Finish without Tor](#finish-without-tor).

**Install it**, in the virtual machine:

1. In a terminal, run `uname -m`. It prints `x86_64` or `aarch64`.
2. In Firefox, open <https://download.torproject.org/tor-browser-for-desktop/>. Scroll down to the table. In the row
   **GNU/Linux (x86_64)** or **GNU/Linux (aarch64)**, in the column **Stable**, click **Download** and then **Sig**. The second one is the signature, a small
   file that ends in `.asc`. You need both, in your **Downloads** folder. Get them from this page only.
3. Check that the file really comes from the Tor Project. This follows
   [their guide](https://support.torproject.org/tor-browser/getting-started/verifying-tor-browser/). First their key. Run these one at a time:

   ```
   cd ~
   ```
   ```
   gpg --auto-key-locate nodefault,wkd --locate-keys torbrowser@torproject.org
   ```
   ```
   gpg --output ./tor.keyring --export 0xEF6E286DDA85EA2A4BA7DE684E2C6E8793298290
   ```

   The `--locate-keys` line didn't find the key? Then get it with the line their guide has under "Workaround (using a public key)", and run the
   `--export` line again after it. We used the key file from that part of their guide.

   ```
   curl -s https://openpgpkey.torproject.org/.well-known/openpgpkey/torproject.org/hu/kounek7zrdx745qydx6p59t9mqjpuhdf | gpg --import -
   ```
4. Then the file:

   ```
   gpgv --keyring ./tor.keyring ~/Downloads/tor-browser-linux-*.tar.xz.asc ~/Downloads/tor-browser-linux-*.tar.xz
   ```

   **It worked if** it says `Good signature from "Tor Browser Developers (signing key) <torbrowser@torproject.org>"`. If it doesn't, delete the
   files and start again. Don't open them.
5. Unpack it and start it:

   ```
   tar -xf ~/Downloads/tor-browser-linux-*.tar.xz
   ```
   ```
   ~/tor-browser/Browser/start-tor-browser --detach
   ```

   **It worked if** a window opens with **Connect to Tor** and a **Connect** button. Don't click it yet.

**Capture it:**

1. Close Firefox and every other program. Start a new capture.
2. In Tor Browser, click **Connect** and wait until it says you're connected.
3. Open `https://` and your site. Wait until the page is there, then ten seconds more. Stop the capture.
4. Go through all [the filters](#the-filters), the same ones as before.
5. Go to **Statistics**, **Conversations**, and sort by **Bytes**. Which address did most of the traffic go to? Write it down.
6. Close Tor Browser, open Firefox, and look that address up in the Tor Project's public list, [Relay Search](https://metrics.torproject.org/rs.html).

**When it doesn't connect.** A network can block Tor, and so can a provider. It looked like this for us: Tor Browser tried for minutes and then said **Tor Browser could not
connect to Tor** and **Connecting to a Tor relay failed**. In Wireshark there were connections that nobody answered: many `[SYN]` rows, with
no `[SYN, ACK]` behind them. We don't know what stopped it. If you get this:

- Try once more. If it fails again, stop. A block can be a rule, so don't use bridges or other ways around it on a network that isn't yours.
- You may have another network where you're allowed to use Tor, for instance at home. Try it there.
- Otherwise, go on with the next part.

#### Finish without Tor

You can finish the lab without it. Nobody should have to break a rule for this.

1. Fill in column D from the Tor Project's own pages: [About Tor](https://support.torproject.org/about-tor/),
   [the protections Tor provides](https://support.torproject.org/about-tor/introduction/protections/) and
   [types of relays](https://community.torproject.org/relay/types-of-relays/). Write **not measured** above the column, and the page next to
   each answer.
2. If you tried and it didn't connect, write down what the capture of that try shows. What could the observer learn from a visit that never happened?
3. Say in your answers why you didn't measure it.

### Your results

Copy this table and fill it in from your own captures. In each box write **yes**, **no** or **partly**, and the filter that showed
it.

Date: \_\_\_\_\_\_ Site: \_\_\_\_\_\_ Browser and version: \_\_\_\_\_\_ Resolver in setup C: \_\_\_\_\_\_ Wireshark version: \_\_\_\_\_\_

| What an observer on my network can read | A. Plain HTTP | B. HTTPS | C. HTTPS and encrypted DNS | D. Tor |
|---|---|---|---|---|
| The lookup of the site | | | | |
| The site's name in a Client Hello | | | | |
| The page (my word) | | | | |
| The site's address | | | | |
| Sizes and times | | | | |
| Which resolver I use | | | | |
| That I use Tor | | | | |
| Something I didn't expect | | | | |

Names from the quiet minute: \_\_\_\_\_\_

### What your result shows, and what it doesn't

It shows what stood readable in **your** traffic, to **one** site, with **these** versions, on **this** day. Somebody who can see your
packets go by, such as whoever runs the Wi-Fi or your internet provider, could read the same things.

It doesn't show:

- that every site behaves like yours. Other sites use other servers, and load other things
- what the website, the resolver or the Tor relays see. They're at other places on the path, and they see other things
- that nobody can work out what you did. You looked for words. Sizes and times can still say something, like in step 5 of Part 1
- that a setting is always safe because it worked once

### What to hand in

1. **A diagram** of the path from your computer to the site: your network, your provider, the resolver, the site, and the relays
   for setup D. For each setup, mark what can be read at which point.
2. **Your table**, filled in, with the date, the versions and the filters you used.
3. **Short answers**, two or three sentences each:
   - What did each extra protection take away from the observer? Name the packet that shows it.
   - What could the observer read in every setup, and why is that hard to hide?
   - Encrypted DNS takes something from one party and leaves it with another. Who, and would you trust them more?
   - Which of your zeros could have had another reason, and how did you rule it out?
   - What does your result not prove?

**No capture files, and no pictures that show your own public address, other people's names or anything you signed in to.** If you
left Tor out or it didn't connect, do [Finish without Tor](#finish-without-tor). That's a complete lab too.

Your instructor tells you how and when to hand it in.

### On your own computer

If you can't run a virtual machine, you can do Part 2 on your own computer. Close everything first: mail, chat, cloud
storage, other browsers. Your capture is still going to hold a lot more, and more of it is personal, so be strict about
deleting it.

1. Install Wireshark from [wireshark.org](https://www.wireshark.org/download.html).
   - **Windows:** run the installer and leave **Npcap** selected. Wireshark can't capture without it
     ([Wireshark's guide for Windows](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallWinInstall.html)).
   - **Mac:** drag Wireshark to **Applications**, then open **Install ChmodBPF** from the same disk image, which gives you the right to capture
     ([Wireshark's guide for macOS](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallOSXInstall.html)).
   - **Linux:** install the package `wireshark`, say yes when it asks if non-superusers may capture, and add yourself to the group `wireshark`
     ([Wireshark's guide for Linux](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallUnixInstallBins.html)).
2. Install [Firefox](https://www.mozilla.org/firefox/), and Tor Browser from the
   [Tor Project](https://www.torproject.org/download/).
3. In Wireshark pick the interface where the line moves, typically your Wi-Fi. Go to **Capture**, **Options** and switch **promiscuous
   mode off**, so it only takes your own computer's packets.
4. Turn off a VPN if you use one, or everything goes to one address and you see nothing else.
5. Do steps 2 to 5 the same way, with these differences:
   - **Windows:** the check in step 2 is `curl.exe -s -o NUL -w '%{http_code}\n' http://example.com/`, and the same with `https://`.
   - **Mac:** a private window in Firefox is `Cmd + Shift + P`.
   - **Before each setup, make the computer forget the names it looked up.** Closing Firefox isn't enough here, because the system remembers them
     too, and then you see no lookup. Windows, in PowerShell: `ipconfig /flushdns` (if it says it needs elevation, open PowerShell as administrator).
     Mac, in Terminal: `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`. Ubuntu: `resolvectl flush-caches`.
   - **Tor Browser:** get the file for your own system, and check and install it as
     [the Tor Project's guide](https://support.torproject.org/tor-browser/getting-started/verifying-tor-browser/) says for that system.

We didn't try this way. The steps come from Wireshark's own guide, as it was on December 25, 2026.

### Clean up

Close Wireshark without saving, and delete every capture you did save (files that end in `.pcapng`). Set Firefox's encrypted DNS back to
what you want to keep. If you don't need the virtual machine anymore, delete it as [VM_SETUP.md](../VM_SETUP.md) says.

## Stop the lab, and come back later

In the terminal, in the lab's folder:

```
docker compose down
```

**It worked if** every line ends in `Removed`. On Windows and Mac you can then quit Docker Desktop.

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/network_observer_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Open `http://localhost:6085` in your browser.

## Troubleshooting

**The lab of Part 1**

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder. Run `cd ~/HumanBehaviorsPrivacy_Labs-main/network_observer_lab` |
| An error with `gateway mode` or `isolated` | Your Docker is older than version 28. Update it (step 1), then run step 4 again |
| `port is already allocated`, `address already in use` or `ports are not available` | Another program uses port 6085. Open `compose.yaml` in a text editor, change `"127.0.0.1:6085:6080"` to `"127.0.0.1:6095:6080"`, save, run step 4 again, and open `http://localhost:6095` instead |
| `Pool overlaps with other one on this address space` | Another Docker network uses the lab's addresses (`10.20.15.x`). Stop the other Docker project that uses it (`docker compose down` in its folder), then run step 4 again |
| `no space left on device` | Free up disk space (see [What you need](#what-you-need)), then run step 4 again |
| The build stops with `Killed` or `cannot allocate memory` | Docker has too little memory. Close other programs and run step 4 again. It goes on where it can |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again |
| `is unhealthy`, or the page at `http://localhost:6085` doesn't open | Run `docker compose down`, then step 4 again |
| The lab's screen says **Disconnected** or has a **Connect** button | Click **Connect**, or reload the page |
| A window in the lab is gone or looks wrong | Wait ten seconds, it opens again by itself. If not, close it with its **X** |
| `This site can't be reached` in the lab's browser | Look at the address for a typo. The lab's browser only knows the lab's own names, such as `library.example` |
| Wireshark says `No packets captured` | Nothing happened between start and stop. Start a capture first, then open the page |
| Far fewer rows than the guide says | The filter bar isn't empty, or the browser wasn't fresh. Clear the filter. Still? Close the browser with its **X** and do the step again |
| A check says `FAIL` | Close other heavy programs, run `docker compose down`, then steps 4 and 5 again |

**Your own capture in Part 2**

| What you see | What to do |
|---|---|
| Wireshark shows no interfaces, or says you don't have permission | You haven't restarted since `vm_setup.sh --wireshark`, or you ran it without `--wireshark`. Run it again and restart. Don't start Wireshark with `sudo` |
| No packets | You picked another interface. Go back to the list and take the one where the line moves |
| The `http` filter shows nothing in setup A | The address became `https://`. Type `http://` in front, in a new private window. Still? The site sends you on: pick another one (step 2) |
| Zero `dns` rows in setup A or B | Firefox still remembered the name, or its encrypted DNS isn't **Off**. Close all of Firefox, check the setting, and do it again |
| Firefox says it can't look up the site safely in setup C, or that there's a problem with your internet connection | The network may block that provider. Pick another provider from the list, and write down that you did |
| Tor Browser doesn't connect | See **When it doesn't connect** in [step 5](#step-5-tor) |

Still stuck with Part 1? Copy the last command you typed and everything it printed, and send that along with your question. If the lab
doesn't start, add what `docker compose logs` prints. (It can be empty.) Never send a capture of Part 2.

## Removing everything

In the lab's folder, this removes the lab's containers, networks, data and images, and nothing else:

```
docker compose down --volumes --rmi local
```

Then delete the folder `HumanBehaviorsPrivacy_Labs-main` and the file `labs.zip` or `labs.tar.gz` from your home
folder. Docker also keeps a build cache, about 4 GB for this lab. If you don't use Docker for anything else, `docker builder prune --all`
frees that space, and you can uninstall Docker Desktop like any other app.

For Part 2, see [Clean up](#clean-up).

## What each file is

| File | What it is |
|---|---|
| `compose.yaml` | The five containers and the two networks |
| `resolv.conf` | Tells the containers to ask the lab's own resolver for names |
| `net/Dockerfile` | How the image for the servers is built |
| `net/resolver.sh`, `net/named.conf`, `net/names.zone` | The resolver: its certificates, its settings and the lab's names |
| `net/web.py`, `net/shell.html` | The library's website, and the update server |
| `desk/Dockerfile` | How the image for the lab's computer is built, with Wireshark from its source code |
| `desk/screen.sh`, `desk/desk.py`, `desk/openbox.xml` | Start the screen, open the two windows, and open them again when you close them |
| `desk/start.html` | The page a fresh browser starts with |
| `desk/wireshark/` | Wireshark's settings for the lab |
| `desk/background.py` | The small update checker of step 7 |
| `desk/check.py` | The checks of step 5 |
| `images/` | The pictures in this guide |

## Where the facts come from

- Wireshark's [User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/) and its page on [capture setup](https://wiki.wireshark.org/CaptureSetup)
- TLS: the name in the first message, and Encrypted Client Hello, in [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849)
- DNS over HTTPS: [RFC 8484](https://www.rfc-editor.org/rfc/rfc8484). What a resolver still sees: [RFC 9076](https://www.rfc-editor.org/rfc/rfc9076)
- Tor: the Tor Project's pages, linked at each step
