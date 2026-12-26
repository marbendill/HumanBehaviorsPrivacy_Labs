# The data flow lab

An app's privacy policy tells you where your data goes, if you know how to read it. In this lab you take a made-up
parking app, write down every flow of data its policy describes, check those words against the app's settings, and
decide which flows fit and which don't. Then you do the same for a real app you use.

**Time:** about 30 minutes to set up the first time (mostly downloads), 40 minutes for Part 1, and 90 minutes for Part 2.

You don't need to know Docker or the command line. Do the steps in order. Every step says what you should see when
it worked. If you see something else, go to [Troubleshooting](#troubleshooting) before you go on.

> The lab's browser is cut off from the internet and can only open the lab's own pages. It never touches the
> browser, cookies or history on your computer. The parking app, the college and the driver in it are made up.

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
- [Part 1. The parking app, step by step](#part-1-the-parking-app-step-by-step)
- [Part 2. A real app you pick](#part-2-a-real-app-you-pick)
- [Stop the lab, and come back later](#stop-the-lab-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [What each file is](#what-each-file-is)
- [Where the method comes from](#where-the-method-comes-from)

## What you do and learn

By the end you can:

- find the flows of data in a privacy policy, and describe each one with five values
- draw them, so you see at a glance who gets what
- check the policy's words against the app's settings and the phone's permissions
- judge each flow by what people expect in that situation, and say which value decided it
- name the kind of privacy problem, with Daniel Solove's list

The method is Helen Nissenbaum's **contextual integrity**. It says privacy is about whether a flow of information is
appropriate for the situation it's in. To judge a flow you need five values:

| Value | The question | In the worksheet |
|---|---|---|
| Sender | Who sends it? | **Sender** |
| Recipient | Who gets it? | **Recipient** |
| Subject | Who is it about? | **About whom** |
| Information type | What kind of information is it? | **Information** |
| Transmission principle | Under what condition does it move? | **On what terms** |

Docker runs small, separate Linux systems called **containers** on your computer. This lab starts four:

| Container | What it does |
|---|---|
| `web` | The made-up app StallFinch, the made-up phone's settings, and the flow worksheet |
| `dns` | Turns the lab's names into addresses |
| `browser` | A real Chromium browser and the worksheet, side by side on one screen |
| `view` | Shows that screen in your own web browser, at `http://localhost:6081`, on your computer only |

The first three are on a closed network with no way to your home network or the internet.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux.
- 8 GB of memory or more, and 15 GB of free disk space.
- Internet for steps 1 to 4 (about 1.3 GB for the lab, plus Docker itself). After that the lab runs offline.
- On Windows: an administrator's password once, if WSL 2 (the part of Windows that Docker runs on) was never turned on.
- For Part 2: an app you use, and the phone or computer you use it on.

Everything here is free for personal and classroom use.

**What it was tried on:** a Mac with Apple silicon, both with its own kind of processor (arm64) and with the kind most
Windows computers have (amd64, emulated). It was not tried on a Windows computer. The Windows steps follow Docker's
own guide as it was on December 25, 2026. The virtual machine was tried with the tracker lab, not with this one.

> **Can't run Docker at all?** You can still do the whole method by hand. Read Part 1 here on GitHub (the pictures
> show the policy and the settings), then do Part 2 with paper, or with the [blank sheets](#blank-sheets) copied into
> a document.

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

- Before step 4, open a terminal in the virtual machine and run `cd ~/HumanBehaviorsPrivacy_Labs-main/data_flow_lab`
- The address `http://localhost:6081` works in the virtual machine's own Firefox, not in the browser on your computer.
- Make the virtual machine's window as big as you can. The lab's screen shows two windows side by side.
- The files you save in this lab end up in the virtual machine. To get them out, send them from its Firefox.
- The setup script needs no extra option for this lab.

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
cd ~/HumanBehaviorsPrivacy_Labs-main/data_flow_lab
```
```
ls
```

**It worked if** the list has `browser`, `compose.yaml`, `images`, `README.md`, `resolv.conf` and `server`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/data_flow_lab` line again first.

## Step 4. Start the lab

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It can take 5 to 20 minutes, depending on your internet, and
prints a lot of text. Leave the window open and wait for the prompt to come back.

**It worked if** the last lines say **Healthy** for all four containers (`data-flow-lab-dns-1`, `web-1`, `browser-1`
and `view-1`) and there is no line with `Error`.

![The end of the start command in a terminal: all four data-flow-lab containers say Healthy](images/01-lab-started.png)

## Step 5. Check the lab

```
docker compose exec browser check
```

This takes a few seconds, or up to half a minute on a slower computer. It opens the lab's pages in a hidden browser of its own, fills in a practice sheet, and tests
that the lab is cut off. It doesn't touch your own sheets, so you can run it any time.

**It worked if** you see this:

```
== the lab works
PASS  the lab's screen is on, with its two windows open
PASS  the start page and the app's policy open, and the policy has its six parts
PASS  there is no account without the tick in the one box
PASS  the settings page has four switches, all on
PASS  the phone's page of permissions opens
PASS  the worksheet refuses a kind of data on its own
PASS  it draws five flows between five boxes, and the unnamed recipient is dashed
PASS  it keeps a verdict, and the Part 2 sheet is a sheet of its own
PASS  Save writes a table and a picture
== the lab is cut off
PASS  the lab's browser cannot reach the internet
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab's browser has no route out
all checks passed
```

![The check in a terminal: thirteen lines that start with PASS, and the last line says all checks passed](images/02-check-passed.png)

## Step 6. Open the lab's screen

1. Open the web browser you normally use (Chrome, Edge, Firefox or Safari).
2. Click the address bar at the top, type `http://localhost:6081` and press **Enter**. Type the `http://` too.
3. Make the window as big as you can.

**It worked if** you see two windows inside the page: **1** the lab's browser, where you read, and **2** the flow
worksheet, where you write.

![The lab's screen when it first opens. 1: the lab's browser with the page A made-up parking app and two boxes, The app and The phone. 2: the empty flow worksheet with six fields](images/03-first-screen.png)

The worksheet knows nothing about any app. It only draws what you type. These are its buttons:

| Button | What it does |
|---|---|
| **Part 1 sheet**, **Part 2 sheet** | Two separate sheets: one for the parking app, one for your own app |
| **Full sheet** / **Side by side** | Makes the worksheet fill the screen and shows the table, or puts it back next to the browser |
| **Save** | Writes the sheet you're on to two files: a picture and a table |
| **Clear sheet** | Empties the sheet you're on. It asks for a second click |
| **Start page** | Takes the lab's browser back to the first page |

Your sheets are kept by themselves while you work, also when you stop the lab. Type your words in: copy and paste
doesn't go straight from your computer into the lab's screen.

## Part 1. The parking app, step by step

StallFinch is a parking app for Fernhollow College. Neither exists. The driver is Robin, who is made up too.
Everybody who follows these steps gets the same sheet.

### 1. Sign up

1. On the left, click **The app**. The sign-up page is already filled in for Robin.
2. Look at the one box at the bottom: **I agree to the Privacy policy**. Click **Create account** without ticking it.
   The browser tells you to tick the box, and there is no account.
3. Tick the box and click **Create account**.

**You should see** `You are parked in Lot C`.

![The sign-up page with Robin's details. A box is drawn around the ticked line I agree to the Privacy policy](images/04-sign-up.png)

**What it means:** one tick covers the whole policy, and without it you don't get the app. Remember that for step 7.

### 2. See what is not a flow

1. On the left, click **Privacy policy** and find part 2, **Your location**.
2. On the right, make sure **Part 1 sheet** is selected. In **Information**, type `Phone location`. Leave the rest empty.
3. Click **Add flow**.

**You should see** `Not a flow yet. Missing: sender, recipient, about whom, on what terms.`

![The policy on the left, and on the right the worksheet with only Phone location filled in. A box is drawn around the message Not a flow yet. Missing: sender, recipient, about whom, on what terms](images/05-not-a-flow.png)

**What it means:** a list of data types only tells you what they have. It doesn't tell you who gets it, and you can't
judge a flow without that.

### 3. Read the policy for flows

Read the whole policy on the left. Scroll down to see all six parts. Look for the verbs that move data: **give, use,
send, share**. At each one, stop and ask who is getting what.

> 1. **Your account.** You give us your name, campus email, license plate and permit number. We use them to set up
>    your account.
> 2. **Your location.** We use your phone's location only while the app is open, to show you open spaces nearby.
> 3. **Permit checks.** We send your plate and the times you arrive and leave to the Campus Parking Office, so its
>    officers can check permits and time limits.
> 4. **Student success.** We send the times you arrive and leave to the Student Success Office, which uses them to find
>    students who may be missing class.
> 5. **Partners.** We may share information about your visits with trusted partners to improve your experience.
> 6. **Your agreement.** When you create an account, you agree to this policy.

Look at the vague words in part 5. They **may** share it, so do they or don't they? **Trusted partners**, so who is that?

**What it means:** five of the six parts move somebody's data, so there are five flows to write down.

### 4. Write and draw the five flows

Fill in the six fields for flow 1 and click **Add flow**. (Clear what is left in **Information** from step 2 first.) The
sixth field, **Found in**, is your evidence: where somebody else can check you.

![The worksheet with the six fields of flow 1 filled in: Driver, StallFinch app, Driver, the information, To set up the account, and Policy 1. A box is drawn around the button Add flow](images/06-flow-1.png)

Then do flows 2 to 5 the same way.

| | Sender | Recipient | About whom | Information | On what terms | Found in |
|---|---|---|---|---|---|---|
| **1** | `Driver` | `StallFinch app` | `Driver` | `Name, email, plate, permit` | `To set up the account` | `Policy 1` |
| **2** | `Driver` | `StallFinch app` | `Driver` | `Phone location` | `Only while the app is open` | `Policy 2` |
| **3** | `StallFinch app` | `Campus Parking Office` | `Driver` | `Plate, arrive and leave times` | `To check permits and time limits` | `Policy 3` |
| **4** | `StallFinch app` | `Student Success Office` | `Driver` | `Arrive and leave times` | `To find students who may miss class` | `Policy 4` |
| **5** | `StallFinch app` | `Trusted partners` | `Driver` | `Visits` | `To improve your experience` | `Policy 5` |

For flow 5, also tick **The recipient is not named** before you click **Add flow**.

- Spell a name the same way every time. `StallFinch app` and `Stallfinch app` become two boxes.
- Made a mistake? Click the flow's number in the drawing, then **Edit flow** or **Delete flow**.

**You should see** five arrows between five boxes. Arrow 5 and the box **Trusted partners** are dashed.

![The worksheet with five numbered arrows: 1 and 2 from Driver to StallFinch app, 3 to Campus Parking Office, 4 to Student Success Office, and 5, dashed, to a dashed box Trusted partners. A box is drawn around arrow 5 and Trusted partners](images/07-five-flows.png)

**What it means:** Robin gave the data once, but then it keeps moving. Each time it goes to somebody new, that's another
flow with its own five values. And where the policy doesn't say who gets the data, don't guess and don't leave the flow
out. That gap is one of the things you found.

### 5. Check the words against the settings

So that's what they say. Now see how the app is set up.

1. On the left, scroll up and click **Settings**. Read all four switches. Look at **Automatic check-in**.
2. On the right, click **Start page**. Then, on the left, click **The phone**, and look at **Location**.

**You should see** `Uses your location to note when you arrive and leave, even when the app is closed.` in the settings,
switched on, and `Allowed all the time` on the phone.

![Two screens. 1: in the app's settings, Automatic check-in is on and says even when the app is closed. 2: on the phone's page, Location says Allowed all the time](images/08-settings-and-phone.png)

The policy said **only while the app is open**. Both can't be true. So correct flow 2:

3. In the drawing, click the number **2**, then click **Edit flow**.
4. Change **On what terms** to `All the time, even when closed`.
5. Change **Found in** to `Settings and phone, against Policy 2`, and click **Save flow 2**.

![The worksheet while flow 2 is edited, with the new words in On what terms and Found in. A box is drawn around the button Save flow 2](images/09-edit-flow-2.png)

Two more things to look for in the settings:

- **Who are the partners?** **Better experience** says `Shares your visits with our partners.` There's still no name, so
  flow 5 stays dashed.
- **Is there a switch for flow 4?** No. The Student Success Office isn't on the settings page or the phone's page.

**What it means:** you go with the switches because they are what's turned on right now. The policy's version goes on
your list of questions for the company.

### 6. Judge a flow that fits

Judging takes three things: the **context** (what situation is this?), the **norm** (what do people expect here?) and
then a verdict.

1. Click **Start page**, then **The app**, then **Privacy policy**, so you can read part 3 again.
2. In the drawing, click the number **3**.
3. In **Context**, type `Campus parking`.
4. In **What people expect here**, type `Officers check who is parked, and for how long`.
5. In **Value that decided it**, choose **Recipient**.
6. Click **Fits**, then **Close**.

**You should see** arrow 3 turn green, with the word **fits**.

![Flow 3 opened in the worksheet, with the context, the expectation and the deciding value filled in, and the verdict Fits. A box is drawn around these fields and buttons](images/10-judge-flow-3.png)

**What it means:** the office is the one you'd expect, and it gets what it needs to check a car. This isn't only for
finding problems.

### 7. Judge a flow that doesn't fit, and name the problem

1. Click the number **4**. The context is `Campus parking` again, because that's where the data came from.
2. In **What people expect here**, type `Parking times are used for parking, not for class`.
3. In **Value that decided it**, choose **Recipient**.
4. Click **Does not fit**. A list opens: the sixteen activities that Daniel Solove says cause privacy problems, in four
   groups. (What each one means is in [the table in Part 2](#soloves-sixteen-in-plain-words).)
5. Click **Secondary use**, then **Close**.

![Flow 4 opened in the worksheet with the verdict Does not fit, and below it Solove's sixteen in four groups: Collection, Processing, Dissemination and Invasion. A box is drawn around Secondary use](images/11-name-the-problem.png)

**What it means:** flows 3 and 4 have the same arrive and leave times, from the same app, about the same driver. What
changed is who gets them and on what terms, and that turns the answer.

**But Robin ticked the box, so doesn't that settle it?** Not by itself. It's one tick for the whole policy. It covers
flow 3 and flow 4 the same way, so it can't tell them apart. There's no account without it, and there's no switch for
flow 4. Solove says that if a person consents to most of these activities there's no privacy violation, and also that
what counts as valid consent is still an issue. So don't stop at "the user agreed". Ask who agreed, to which flow, and
what they could have known.

### 8. Judge the rest

Do flows 2, 5 and 1 the same way. The context is `Campus parking` each time.

| | What people expect here | Value that decided it | Verdict | Problem |
|---|---|---|---|---|
| **2** | `It looks for me when I look for a space` | On what terms | **Does not fit** | Surveillance |
| **5** | `It depends on who receives them` | Recipient | **Cannot judge** | Exclusion |
| **1** | `They need to know whose car it is` | Information | **Fits** | |

Then click **Full sheet**.

**You should see** the drawing on top and the table under it: two flows fit, two don't, and one can't be judged until
somebody names the partners. Scroll down to see the last row.

![The full sheet: the drawing with arrows 1 and 3 green, 2 and 4 red, and 5 gray and dashed, and under it the table with the five values, where each was found, what people expect, the verdict, the deciding value and the problem](images/12-full-sheet.png)

**What it means:** **Cannot judge** is a perfectly good answer when a value is missing.

These verdicts, expectations and problem names are one person's judgment, typed in. The lab doesn't work them out, and
you may disagree. For instance, somebody could say flow 4 helps students who are struggling. That's a fair argument. Then
you weigh it: what does the student get out of it, what does it cost them, and is it what a parking app is for?

### 9. Save your sheet

1. Click **Save** and wait for `Part 1 saved.`
2. In the terminal, in the lab's folder, copy the files out:

   ```
   docker compose cp browser:/work/my-flows .
   ```

3. Open the new folder `my-flows`. On Windows, type `explorer my-flows`. On a Mac, `open my-flows`. On Linux,
   `xdg-open my-flows`.

**You should see** two files: `part-1.png` (the drawing and the table as a picture) and `part-1.csv` (the table, which opens in
Excel, Numbers, LibreOffice or Google Sheets).

Click **Side by side** to go back.

## Part 2. A real app you pick

Now you do it for an app you use. There's no answer sheet for this part, because the result depends on your app, on the
day you look, and on your judgment.

**Before you start, the rules:**

- Use only two sources: the **privacy policy** the company publishes for everybody, and **your own settings screens**, in
  the app and on your own phone or computer.
- Don't use somebody else's account or phone, don't make fake accounts, don't record the app's traffic, and don't take
  the app apart or test the company's site.
- You only look. You don't have to change a setting or agree to anything new. Leave the switches as you found them
  while you write, so your notes match.
- Write **kinds** of information (`My location`), never your real data. No real names, addresses, numbers or health
  details, not in the sheet and not in a picture.
- What an app is can say something about you. Pick one you don't mind other people knowing about.

### Step 1. Pick the app

Take an app that has an account, asks for at least one permission (such as location, contacts or the camera), and has
settings you can open. Good kinds: fitness, parking or transit, food delivery, a store's rewards app, weather, a
campus app, a game with accounts. A huge company with one policy for all its products makes it harder, so a smaller app is
the better first choice.

### Step 2. Find its policy

Look in the app under **Settings**, **About**, **Legal** or **Privacy**, or at the bottom of the company's website. Make sure it is
the policy for the app, not only for the website. Open it in the web browser on your computer, **not** in the lab's browser,
which can't go online. Fill in sheet A below.

### Step 3. Find the flows

Real policies are long, so don't read from top to bottom. Read the parts about what they collect, how they use it, who they share
it with, and your choices.

- Look for the verbs, as in Part 1: give, collect, use, send, share, disclose, sell, receive.
- Search the page (`Ctrl + F`, on a Mac `Cmd + F`) for the vague words `may`, `certain`, `some`, `as needed`, `partners`. When you hit one,
  write down what it doesn't tell you.
- One sentence often holds several flows. "We share your email and location with advertisers and service providers" has two
  recipients, so it's at least two flows.

Pick **5 to 8 flows**. Don't try to get them all. Take at least:

- two from you to the app
- two from the app to somebody else
- one where the recipient isn't named, if the policy has one
- one you think is fine

### Step 4. Write and draw them

On the lab's screen, click **Part 2 sheet**. It's empty, and your Part 1 sheet stays as it is.

![The worksheet's buttons. 1: Part 2 sheet, for your own app. 2: Full sheet, to see the table. 3: Save, when you are done](images/13-part-2-buttons.png)

Write each flow as in Part 1. Use **1** for your own app's sheet, **2** to see the table, and **3** when you're done.

- For yourself, pick one word and stay with it, such as `User`.
- Keep the words in **Information** short, two to four words, so the drawing stays readable.
- In **Found in**, write the title of the section, so somebody else can find the sentence.
- A group such as `advertising partners` isn't a name. Tick **The recipient is not named**.

### Step 5. Check them against your settings

Look in two places, and write down what you see today:

1. **The app's own settings.** Look under Privacy, Data, Ads, Sharing, Location and Notifications. Which switches are on? Did
   you turn them on, or were they on already?
2. **The device's permissions for that app.**
   - **Android:** open **Settings**, tap **Apps**, tap the app (**See all apps** if it isn't there), then **Permissions**. Tap one to see its choices. For
     location they can be **All the time**, **Allow only while using the app**, **Ask every time** and **Don't allow**.
     ([Google's steps](https://support.google.com/android/answer/9431959))
   - **iPhone:** open **Settings**, tap **Privacy & Security**, tap a kind of information such as **Location Services**, and find
     the app. For location the choices are **Never**, **Ask Next Time Or When I Share**, **While Using the App** and **Always**.
     ([Apple's steps for location](https://support.apple.com/en-us/102647))
   - The names can be a little different on your phone.

Where the settings and the policy don't agree, correct the flow as you did with flow 2, and say so in **Found in**. If they
agree, that's a finding too: write `policy and settings agree`.

Is there a flow in the policy with no switch at all? Is there a switch the policy doesn't mention? Put both on sheet D.

### Step 6. Judge each flow

For every flow, fill in the context, what people expect there, and the value that decided it. Then choose the verdict.

- Write the expectation **before** the verdict, and write it so that somebody could disagree with it.
- The context is where the data came from. For a fitness app that's more like "tracking my own exercise" than "health care".
- Stuck? Change one value in your head. Would it still be fine with another recipient? With other terms? The value that
  turns your answer is the one that decided it.
- "It's normal, every app does this" isn't a reason yet. Usual isn't the same as right.
- "I agreed to it" isn't a reason yet either. Ask what you agreed to, and what you could have known.
- Then argue the other side. For one flow, write down the best reason somebody could give against your verdict.
  The worksheet has no field for it, so put it under sheet D.

### Step 7. Name the problem

For each flow that doesn't fit, pick the activity from Solove's list that you'd complain about first. For one you can't judge, pick
one only if it helps. More than one can be true, and the sheet keeps one, so put others in your notes.

#### Solove's sixteen, in plain words

| Group | Activity | What it is |
|---|---|---|
| Collection | Surveillance | Watching, listening to or recording what a person does |
| | Interrogation | Questioning or probing a person for information |
| Processing | Aggregation | Putting different pieces of data about a person together |
| | Identification | Linking information to a particular person |
| | Insecurity | Being careless with stored information, so it can leak or be misused |
| | Secondary use | Using information for a different purpose than it was collected for, without the person's consent |
| | Exclusion | Not letting a person know about the data others have on them, or have a say in it |
| Dissemination | Breach of confidentiality | Breaking a promise to keep information confidential |
| | Disclosure | Revealing something true about a person that changes how others judge their character |
| | Exposure | Revealing a person's nudity, grief or bodily functions |
| | Increased accessibility | Making information easier to get at than it was |
| | Blackmail | Threatening to disclose personal information |
| | Appropriation | Using a person's identity for somebody else's aims |
| | Distortion | Spreading false or misleading information about a person |
| Invasion | Intrusion | Disturbing a person's peace or time alone |
| | Decisional interference | The government interfering in a person's private decisions |

**Disclosure** is the one people get wrong. It isn't every kind of sharing, only the narrow kind in the table.

Source: Daniel J. Solove, "A Taxonomy of Privacy", 154 *University of Pennsylvania Law Review* 477 (2006), pages 490 and 491,
in our words.

### Step 8. Save it

Click **Save**, wait for `Part 2 saved.`, and copy the files out again:

```
docker compose cp browser:/work/my-flows .
```

Now `my-flows` also has `part-2.png` and `part-2.csv`. Open both and check them: is every flow there, and is nothing private in them?

### Blank sheets

The worksheet fills in most of sheets B and C for you: that's what `part-2.csv` is. Copy sheets A and D into a document. If you work
without Docker, copy all four, and draw the diagram on paper: one box for each sender and recipient, one numbered arrow for
each flow, and a dashed line where the recipient isn't named.

**Sheet A. What I looked at**

| | |
|---|---|
| App, and the company behind it | |
| Address (link) of the policy | |
| Date on the policy ("last updated") | |
| Date I read it | |
| Phone or computer, and its system version | |
| App settings screens I opened | |
| Permissions the device gives the app | |

**Sheet B. The flows**

| | Sender | Recipient | Named? | About whom | Information | On what terms | Found in | Do the settings agree? |
|---|---|---|---|---|---|---|---|---|
| **1** | | | | | | | | |
| **2** | | | | | | | | |
| **3** | | | | | | | | |
| **4** | | | | | | | | |
| **5** | | | | | | | | |
| **6** | | | | | | | | |
| **7** | | | | | | | | |
| **8** | | | | | | | | |

**Sheet C. The judgment**

| | Context | What people expect here | Verdict | Value that decided it | Problem (Solove) | Best reason against my verdict |
|---|---|---|---|---|---|---|
| **1** | | | | | | |
| **2** | | | | | | |
| **3** | | | | | | |
| **4** | | | | | | |
| **5** | | | | | | |
| **6** | | | | | | |
| **7** | | | | | | |
| **8** | | | | | | |

**Sheet D. Questions for the company**

| | What the policy or the settings leave out, or where they don't agree | The question I would ask |
|---|---|---|
| **1** | | |
| **2** | | |
| **3** | | |

### What your result shows, and what it doesn't

**It shows** what the company says, what your settings and device allowed on the day you looked, where those two don't agree,
and what is left out. It also shows your judgment, with the reason written down where others can argue with it.

**It doesn't show:**

- What the app really sends. For that you'd need its traffic or its code, and that isn't part of this lab.
- That the company broke a law or a promise. Your verdict and the name from Solove's list aren't legal findings.
- What other users have. Their settings, phone, country and version can be different.
- Every flow. You picked 5 to 8 of them.
- What happens next month. Policies and settings change, so your dates matter.

### What to hand in

1. **The diagram:** `part-2.png`, or a photo of your drawing.
2. **The table:** `part-2.csv`, or sheets B and C.
3. **Sheets A and D**, with the best reason against one of your verdicts under sheet D.
4. **Short answers**, three to six sentences each:
   1. Which flow fits its context best, and which fits worst? Name the value that decided each one.
   2. Where did the policy and the settings agree, and where didn't they? Say exactly where you found each.
   3. Take one recipient that isn't named. What can't you judge without the name? If yours were all named, which vague
      word was the biggest problem instead?
   4. Take the flow that fits worst, and change one value so that it would fit. What would the company have to do?
   5. Did you agree to these flows? To which ones, when, and what did you know at that time?
   6. What does your result not prove?

There is no code to hand in. Look through your files once more for personal information before you send them. Your
instructor tells you where and when.

## Stop the lab, and come back later

In the terminal, in the lab's folder:

```
docker compose down
```

**It worked if** every line says `Removed`. Both your sheets are kept. On Windows and Mac you can then quit Docker Desktop.

![The stop command in a terminal: all four containers and both networks say Removed](images/14-lab-stopped.png)

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/data_flow_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Open `http://localhost:6081` in your browser.

## Troubleshooting

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder. Run `cd ~/HumanBehaviorsPrivacy_Labs-main/data_flow_lab` |
| `ports are not available`, `port is already allocated` or `address already in use` | Another program uses port 6081. Open `compose.yaml` in a text editor, change `"127.0.0.1:6081:6080"` to `"127.0.0.1:6091:6080"`, save, run step 4 again, and open `http://localhost:6091` instead |
| `Pool overlaps with other one on this address space` | Another Docker network uses the lab's addresses (`10.20.101.x`). Stop the other Docker project that uses it (`docker compose down` in its folder), then run step 4 again |
| `no space left on device` | Free up disk space (the lab needs about 15 GB while it builds), then run step 4 again |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again. It goes on where it stopped |
| `is unhealthy`, or the page at `http://localhost:6081` doesn't open | Run `docker compose down`, then step 4 again |
| The lab's screen says **Disconnected** or has a **Connect** button | Click **Connect**, or reload the page |
| A window in the lab is gone or looks wrong | Wait ten seconds: a closed window opens again by itself. If it doesn't, run `docker compose restart browser` and wait ten seconds. Your sheets are still there |
| I see the worksheet, but no fields to type in | You're in the full view. Click **Side by side** |
| A box is in the drawing twice | Its name is spelled in two ways. Click a flow's number, click **Edit flow**, and fix it |
| Two labels in the drawing cover each other | Use fewer words in **Information**, or click **Full sheet**, where there is more room |
| `Could not find the file /work/my-flows` | Click **Save** in the worksheet first |
| `part-1.csv` can't be replaced (Windows) | It's still open in Excel. Close it, and run the `cp` command again |
| A check says `FAIL` | Close other heavy programs, run `docker compose down`, then steps 4 and 5 again |

Still stuck? Copy the last command you typed and everything it printed, and send that along with your question. If the lab
doesn't start, add what `docker compose logs` prints. (It can be empty.)

## Removing everything

Copy your files out first (step 8 of Part 2). This deletes your sheets too. In the lab's folder, it removes the lab's
containers, networks, data and images, and nothing else:

```
docker compose down --volumes --rmi local
```

Then delete the folder `HumanBehaviorsPrivacy_Labs-main` (your `my-flows` folder is in it, so move that first) and the file
`labs.zip` or `labs.tar.gz` from your home folder. Docker also keeps a build cache. If you don't use Docker for anything else,
`docker builder prune --all` frees that space, and you can uninstall Docker Desktop like any other app.

## What each file is

| File | What it is |
|---|---|
| `compose.yaml` | The four containers and the two networks |
| `resolv.conf` | Tells the containers to ask the lab's own DNS server for names |
| `server/Dockerfile` | How the image for the pages and DNS is built |
| `server/dns.sh`, `server/dnsmasq.conf` | The lab's names and its certificates |
| `server/site.py` | The small web server for all the lab's pages |
| `server/pages/` | The app (`home`, `signup`, `policy`, `settings`), the phone (`permissions`), the first page (`start`) and the worksheet |
| `browser/Dockerfile` | How the image for the browser and its screen is built |
| `browser/screen.sh`, `browser/desk.py` | Start the screen, open the two windows, keep your sheets, and do what the worksheet's buttons ask |
| `browser/check.py` | The checks of step 5 |
| `images/` | The pictures in this guide |

## Where the method comes from

- Helen Nissenbaum, "[A Contextual Approach to Privacy Online](https://nissenbaum.tech.cornell.edu/papers/Contextual%20Approach%20to%20Privacy%20Online.pdf)", *Daedalus* 140(4), 2011
- Yan Shvartzshnaider, Noah Apthorpe, Nick Feamster and Helen Nissenbaum, "[Going against the (Appropriate) Flow](https://nissenbaum.tech.cornell.edu/papers/Going%20Against%20the%20(Appropriate)%20Flow.pdf)", 2019: reading
  policies for the five values
- Daniel J. Solove, "[A Taxonomy of Privacy](https://papers.ssrn.com/abstract=667622)", 2006
