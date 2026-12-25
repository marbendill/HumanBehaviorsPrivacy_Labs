# The differential privacy lab

You want to know how many people did something they'd rather not admit. You build two tools that answer questions like
that without giving one person away, in a few lines of Python each. You choose the noise with a number called epsilon,
measure how far off your answers get, and draw it. Then you break it in three ways, to see what a mistake looks like.

After that you do it on your own, with other data and other questions.

**Time:** about 20 to 30 minutes to set up (mostly Docker), an hour for Part 1, and 2 to 3 hours for Part 2.

You don't need to know Docker or the command line. A little Python helps: you should be able to read a loop and a
function. Do the steps in order. Every step says what you should see when it worked. If you see something else, go to
[Troubleshooting](#troubleshooting) before you go on.

> Everybody in these tables is made up. The code here is for learning. Don't use it to publish anything about real
> people: [section 9](#9-the-same-thing-in-opendp) of Part 1 says why, and what to use instead.

## Contents

- [What you learn](#what-you-learn)
- [What you need](#what-you-need)
- [Docker on your computer, or a virtual machine](#docker-on-your-computer-or-a-virtual-machine)
- [Step 1. Install Docker](#step-1-install-docker): [Windows](#windows), [Mac](#mac), [Linux](#linux)
- [Step 2. Open a terminal and check Docker](#step-2-open-a-terminal-and-check-docker)
- [Step 3. Download the lab](#step-3-download-the-lab)
- [Step 4. Start the lab](#step-4-start-the-lab)
- [Step 5. Check the lab](#step-5-check-the-lab)
- [Step 6. Go into the lab](#step-6-go-into-the-lab)
- [Part 1, guided](#part-1-guided)
- [Part 2, on your own](#part-2-on-your-own)
- [What to hand in](#what-to-hand-in)
- [Stop the lab, and come back later](#stop-the-lab-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [What each file is](#what-each-file-is)

## What you learn

- What **differential privacy** promises, and what **epsilon** has to do with it.
- **Randomized response**: everybody adds their own noise before they answer, so nobody has to be trusted.
- The **Laplace mechanism**: one noisy answer from somebody who holds the real data, for a count and for a sum.
- What **sensitivity** and **clipping** are, and why a sum needs a limit.
- How to **measure error against epsilon**, and how to read that plot.
- Three mistakes that run without any error message.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux. Docker Desktop asks for 8 GB of memory on Windows and 4 GB on a Mac. The lab itself uses very little.
- Free disk space: about 1 GB for the lab, plus what Docker itself needs (15 GB free is plenty for both).
- Internet for steps 1 to 4. The lab downloads about 120 MB, on top of Docker itself. After that it runs offline.
- On Windows: an administrator's password once, if WSL 2 (the part of Windows that Docker runs on) was never turned on.

Everything here is free for personal and classroom use.

The lab was tried on an Apple silicon Mac (macOS), with the Linux images for both processor types: `arm64`, and `amd64`
(what most Windows computers and Intel Macs use) in emulation. It was not tried on a Windows computer: those steps come
from Docker's own pages, read in December 2026. It was not tried in a virtual machine or on a Linux computer either.

## Docker on your computer, or a virtual machine

There are two ways to run this lab. Pick one:

- **Docker on your computer** (steps 1 and 2 below). Best for most people.
- **A Linux virtual machine**, if you can't or don't want to run Docker on your computer. Follow
  [`VM_SETUP.md`](../VM_SETUP.md) up to its step 7, then come back here to [step 4](#step-4-start-the-lab) and do everything
  inside the virtual machine. The setup already downloaded the labs. First go to this lab's folder:
  `cd ~/HumanBehaviorsPrivacy_Labs-main/differential_privacy_lab`

What is different for this lab in a virtual machine:

- It's a small lab. The memory and disk size that `VM_SETUP.md` tells you to use are more than enough.
- You need a terminal, and something that opens a picture. There is no web page, so there is no address or port to set up.
- To look at a plot, leave the lab with `exit` and open the picture in the virtual machine's Firefox: `firefox work/sweep.png`
- Your work is saved in the virtual machine, in `differential_privacy_lab/work`. Copy it to your own computer before you
  delete the virtual machine.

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
cd ~/HumanBehaviorsPrivacy_Labs-main/differential_privacy_lab
```
```
ls
```

**It worked if** the list has `compose.yaml`, `images`, `part2`, `programs`, `README.md`, `setup` and `work`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/differential_privacy_lab` line again first.

## Step 4. Start the lab

**Only on Linux** (also in a virtual machine), run this once before the first start:

```
chmod -R a+rwX work
```

It lets the lab save files in your `work` folder. The lab writes as user number 1000, and your own user may have another
number. (It also lets every other account on this computer write in that one folder, if they can get to it.) Windows and
Mac don't need this.

Then, on every computer:

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It takes one to five minutes, depending on your internet, and prints a
lot of text. Leave the window open and wait for the prompt to come back.

**It worked if** the last lines say **Healthy** for `differential-privacy-lab-dp-1` and there is no line with `Error`. (The
picture is from a second start. The first time the numbers on the right are much bigger.)

![A terminal after docker compose up: the last lines say the container differential-privacy-lab-dp-1 is Healthy](images/01-start.png)

## Step 5. Check the lab

```
docker compose exec dp check
```

This takes a few seconds.

**It worked if** you see this:

```
== the lab works
PASS  the riders of Part 1 are the same as in this guide
PASS  the survey with seed 1 gives 15.40%
PASS  the coins and the noise behave the way the formulas say
PASS  the experiment gives the numbers in this guide
PASS  the lab can draw a plot
PASS  OpenDP runs
PASS  part2/members.csv loads: 1500 rows
PASS  the lab can save files in your work folder
== the lab is cut off
PASS  the lab cannot reach the internet
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab has no route out
all checks passed
```

![The check in a terminal: twelve lines that start with PASS, then all checks passed](images/02-check.png)

## Step 6. Go into the lab

So far you typed on your own computer. This command takes you into the lab's own small Linux system:

```
docker compose exec dp bash
```

The start of the line changes to `lab@dp:~$`. From now on, everything you type runs in the lab. List what is there:

```
ls
```

**It worked if** you see the lab's Python programs, the table `riders.csv`, and the folders `part2` and `work`.

![A terminal inside the lab: the prompt is lab@dp and ls shows the programs, riders.csv and the folders part2 and work](images/03-inside.png)

Three things to know:

- **Read a program** with `nano`, for example `nano coins.py`. Move with the arrow keys. Leave with `Ctrl + X`. If it asks
  to save and you didn't mean to change anything, press `N`.
- **Leave the lab** with `exit`. Come back in with `docker compose exec dp bash`.
- **Only the `work` folder is kept.** It's a real folder on your computer (`differential_privacy_lab/work`). Everything else
  in the lab is put back to new every time the lab starts, so you can't break anything.

## Part 1, guided

The story: a made-up bike share has 2,000 riders. It wants to know how many of them have ever ridden without paying, and
how much people ride. And no rider should have to worry about what the answers say about them.

**Differential privacy** is a promise about what you publish: with you in the data or without you, the chance of any
result can only change by a limited factor. The number **epsilon** sets the limit. The factor is *e* (about 2.72) to
the power of epsilon. A small epsilon is strong privacy with less accurate answers. A big one is weaker privacy with better
answers.

Type each command in the lab, at the `lab@dp:~$` prompt. The programs start their random numbers at a fixed place, a
**seed**, so your numbers should be the same as the ones here. The one exception is section 9, and it says so.

### 1. Look at the riders

```
head -5 riders.csv
```
```
nano riders.py
```

**What you should see:** every rider has a number, the minutes they rode last month, and if they ever skipped the fare.

```
rider,minutes,skipped_fare
R0001,500,no
R0002,54,yes
R0003,62,no
R0004,83,no
```

**What it means:** rider R0002 skipped the fare at least once. That's the kind of thing you want to protect. `riders.py` loads
the table into two lists, `minutes` and `skipped`, and every other program uses those. Leave nano with `Ctrl + X`.

### 2. Ask with two coins

The idea is called **randomized response**. Each rider flips a coin where nobody can see it. Heads: they tell the truth.
Tails: a second coin answers for them, heads for yes and tails for no.

```
nano coins.py
```

In `answer`, the last line is the second coin. The rider's truth isn't used there at all. So a yes can always be a coin.
Now run the survey, first with seed 1 and then with seed 2:

```
python3 survey.py 1
```
```
python3 survey.py 2
```

**What you should see:**

| | Seed 1 | Seed 2 |
|---|---|---|
| Said yes | 32.70% | 31.40% |
| Our estimate | **15.40%** | **12.80%** |
| True rate | 12.00% | 12.00% |

![The survey run twice: with seed 1 the estimate is 15.40 percent, with seed 2 it is 12.80 percent, and the true rate is 12.00 percent both times](images/04-survey.png)

**What it means:** about half of the riders told the truth, so they give you half of the true rate. The other half
flipped a second coin, and that's a quarter of everybody saying yes whatever they did. So you take the quarter off and double
what's left: 2 x 32.7 - 50 = 15.4. That's `estimate` in `coins.py`.

A real survey never gets to see the last line. We only have it because we made the riders up.

A yes still says something. Somebody who skipped a fare says yes 3 times out of 4, and somebody who didn't says yes 1 time
out of 4. So a yes is 3 times as likely from somebody who did it. Remember that 3.

### 3. Is the code right?

Same riders, and you got two different answers. One survey can't tell you if the code is right, so run 1,000:

```
nano repeat.py
```
```
python3 repeat.py
```

**What you should see:** a bar for every estimate, from 6% (2 surveys) to 19% (1 survey). The tallest is 12%, with 227 surveys.
The last line is `average 12.05%, spread (SD) 2.01 points`.

![The results of 1,000 surveys as a text histogram, highest at 12 percent, with the average 12.05 percent and the spread 2.01 points](images/05-repeat.png)

**What it means:** the method is right on average, and one survey is typically off by about two points. Look at where the seed is in
the file: it's set once, above the loop. In section 8 you see what happens when it isn't.

### 4. Choose epsilon, then the coin

Two fair coins are the same as one coin that isn't fair: it says the truth 75% of the time and the opposite 25% of the
time. Those are odds of 3 to 1. Epsilon is the natural logarithm of the odds, so here it's about 1.1.

You can turn that around: pick epsilon first, and work out the coin.

```
nano bias.py
```

`truth_chance` is that formula. `estimate` had to change too, because how you correct depends on the coin. Now run 5,000
surveys at each epsilon. It takes a few seconds:

```
python3 bias_table.py
```

**What you should see:**

| epsilon | Tells the truth | Average miss, in riders |
|---|---|---|
| 0.10 | 52.5% | 355.4 |
| 0.50 | 62.2% | 71.1 |
| 1.00 | 73.1% | 33.9 |
| 1.10 (the two coins) | 75.0% | 31.0 |
| 2.00 | 88.1% | 15.4 |
| 4.00 | 98.2% | 4.9 |

![The table of six epsilons: the chance of the truth goes from 52.5 to 98.2 percent and the average miss from 355.4 to 4.9 riders](images/06-epsilon.png)

**What it means:** 240 riders really skipped a fare. At epsilon 0.1 you're off by 355 on average, so that survey is no use to
anybody. At epsilon 4 you're off by 5, but only because people tell the truth 98.2% of the time. There's no row that gives
you both.

### 5. Put the noise on the answer: a count

So far nobody trusted us with their data. But the bike share already knows how long you rode, because it has to bill you. So
now the company holds the real data, and the noise goes on the answer it publishes.

| | Who adds the noise | Who sees the true data |
|---|---|---|
| **Local model** (the coins) | Every rider | Nobody else |
| **Central model** (this step) | The company, once per answer | The company |

How much noise? Enough to hide any one person. The most that one person can change an answer is its **sensitivity**. One
rider more or less changes a count by 1, so that's 1. (From here on, "one person" means one row more or one row less. With
the coins it was the answer of one rider: yes or no.)

The **Laplace mechanism** adds random noise with a size, the **scale**, of sensitivity divided by epsilon. On average, the
answer is off by the scale.

```
nano laplace.py
```
```
python3 bucket.py 1
```

**What you should see:** the riders who rode 60 to 89 minutes, counted once and then released five times at each epsilon:

```
true count 441   (only a lab knows this)
epsilon 0.1    439.56   455.43   447.84   430.46   441.99
epsilon 1      442.81   442.44   440.41   440.74   443.32
epsilon 10     441.00   441.28   441.02   441.00   441.06
```

![Five releases of the count at each of three epsilons. The true count is 441](images/07-count.png)

**What it means:** at epsilon 0.1 you don't know which one to believe. At 1, all five are within 3 riders. At 10, every one rounds to
the true count, and the chance of a result can change by a factor of about 22,000, so there isn't much of a promise left.

### 6. A sum needs a limit

Now the total: all the minutes everybody rode. How much can one rider change that? One rider here delivers food all day
and rode 9,400 minutes. Somebody could ride all month, and that's more than 44,000. To hide that, you'd need a lot of noise.

So you **clip** first. You pick a limit, and everything over it counts as the limit. Then nobody can change the sum by more than
the limit, and that's the sensitivity. Look at `noisy_sum` in `laplace.py` again, and then try five limits at epsilon 1:

```
nano laplace.py
```
```
python3 clip.py
```

**What you should see:**

| Clip at | Lost to clipping | Noise scale | Average miss |
|---|---|---|---|
| 60 | 136,822 | 60 | 136,825 |
| 200 | 38,377 | 200 | 38,362 |
| 600 | 9,933 | 600 | 9,927 |
| 2,000 | 7,400 | 2,000 | 7,393 |
| 10,000 | 0 | 10,000 | 10,098 |

![Five limits for the sum: a low limit loses many minutes, a high limit needs much noise](images/08-clip.png)

**What it means:** if the limit is too low, you cut off real minutes. If it's too high, you add noise you didn't need. The
smallest miss here is at 2,000. But don't pick your limit from a table like this: it was made with the true total, so your
choice gives away something about the riders. Pick it from what you know beforehand. We use 600, because 10 hours a month is a lot
of riding. (Of the 9,933 minutes that costs, 8,800 come from the delivery rider.)

### 7. The experiment: error against epsilon

You release the count and the sum 1,000 times at each of seven epsilons, and write down the average miss, in percent
of the true value:

```
nano sweep.py
```
```
python3 sweep.py | tee work/sweep.csv
```

(`| tee work/sweep.csv` shows the table and also saves it in your `work` folder.)

**What you should see:**

| epsilon | 0.01 | 0.03 | 0.1 | 0.3 | 1 | 3 | 10 |
|---|---|---|---|---|---|---|---|
| Count | 22.830 | 7.792 | 2.291 | 0.760 | 0.228 | 0.075 | 0.024 |
| Sum, clipped at 600 | 25.658 | 8.807 | 4.525 | 4.016 | 4.060 | 4.025 | 4.028 |

![The table of the experiment in the terminal: seven rows with epsilon, the count's miss and the sum's miss](images/09-sweep.png)

Now draw it. This prints nothing when it works:

```
python3 plot.py < work/sweep.csv
```

The picture is `sweep.png` in your `work` folder. Open that folder on your own computer, with the program you always use for files:
it's in your home folder, under `HumanBehaviorsPrivacy_Labs-main`, `differential_privacy_lab`, `work`. Double-click `sweep.png`.

**What you should see:**

![The plot. Both axes are logarithmic. The blue line, the count, falls in a straight line from 22.8 to 0.02 percent. The orange line, the sum, falls at first and then stays flat at about 4 percent](images/10-plot.png)

**What it means:** on both axes, every big step is ten times the last one.

- **The count** is a straight line. Ten times the epsilon gives you a tenth of the miss, like the formula says.
- **The sum** goes flat at about 4%. That's the 9,933 minutes you clipped off. A bigger epsilon makes the noise smaller, and it
  doesn't bring those minutes back. From 0.3 on, you give up privacy and get nothing for it.

To use the plot, start with the miss you can live with. For 1%, go across from 1 on the left to the blue line: that's an
epsilon between 0.1 and 0.3. The orange line never gets there with this limit.

At epsilon 1 the coins were off by about 34 riders, and this count is off by about 1. They're different questions, and that's still a
big gap. It's the price of not having to trust anybody.

### 8. Break it

Three mistakes. All three run without an error message. Read each program first (`nano mistake_budget.py`, and so on).

**Mistake 1: ask over and over.** Every answer has fresh noise at epsilon 0.1. What if you average a lot of them?

```
python3 mistake_budget.py
```

**What you should see:**

| Answers averaged | Average miss | Epsilon spent |
|---|---|---|
| 1 | 10.76 | 0.1 |
| 10 | 3.64 | 1 |
| 100 | 1.14 | 10 |
| 1,000 | 0.38 | 100 |

**What it means:** the noise averages away. Every answer adds its epsilon to the total, and that total is your **privacy
budget**. Count it, and stop when it's gone. (Adding up is the simple way to count. There are tighter ones.)

**Mistake 2: forget to clip.** Somebody knows everybody's minutes, and wants to know one thing: is the delivery rider in the
data? They see one noisy total and guess.

```
python3 mistake_clip.py
```

**What you should see:** clipped at 600, **69.79%** of the guesses are right. Never clipped, with the same noise, **99.96%**.

**What it means:** guessing blind gets you 50%. Epsilon 1 doesn't stop every good guess. It limits them, to about 70% here.
Without the limit, there's no privacy left for him, and the program still says epsilon 1.

**Mistake 3: the seed inside the loop.**

```
python3 mistake_seed.py
```

**What you should see:** five trials, and all five say 439.56. The noise was -1.44, so take it away and you have 441, the true count.

**What it means:** the same seed gives the same noise. If your spread disappears, look for the seed. And anybody who knows the seed can
take your noise away. A seed is good for a lesson, and never for a real release.

![The three mistakes in the terminal: the averaged answers, the guesses about the delivery rider, and five trials that are all the same](images/11-mistakes.png)

### 9. The same thing in OpenDP

There's one more mistake you can't see in the output. A computer rounds its decimals, and with simple code like ours that rounding can give
data away. So for real data, use a library that was made and tested for this, and read its documentation. [OpenDP](https://docs.opendp.org) is one.
It's open source.

```
nano opendp_look.py
```
```
python3 opendp_look.py
```

**Your numbers will be different, every time you run it.** OpenDP draws its own noise and takes no seed. Run it two or
three times and watch them change. (The noise on the bars is small, so one bar can come out the same twice.)

**What you should see:**

- `three bars:` three whole numbers, for under 60 minutes, 60 to 89, and 90 and up. The middle one is usually within a few riders
  of 441, the true count from section 5. Then `epsilon 1.0`.
- `total:` one whole number, usually within a few thousand minutes of 236,638. That's the true total after clipping at 600
  (246,571 - 9,933). Then `epsilon 1.0`.
- `no clipping: input domain must consist of bounded data.` and what to do about it.

Three runs, with three different totals. Don't compare your numbers with these. The parts that stay the same are `epsilon 1.0` and the last line:

![Three runs of the OpenDP program. Each prints three bars and a total with epsilon 1.0, and the message that refuses a sum without a limit. The bars and the total are random and will be different for you](images/12-opendp.png)

**What it means:** these are the same steps you did by hand. You give it the scale, and `map(d_in=1)` tells you the epsilon if one rider
comes or goes. If you publish the bars and the total, you've spent 2. And it refuses the sum without a limit, so that stops
mistake 2.

(`enable_features("contrib")` says it's okay to use parts of the library that haven't finished the project's own review. The version
in this lab, 0.17.0, also marks its older pieces for counting, clipping and summing as deprecated, so check the documentation
before you build on them.)

### What Part 1 does and doesn't prove

- It shows that the averages and the spread are what the formulas say, on this data and with these settings.
- It doesn't prove that the code is private. A program can have a perfect plot and still leak, like mistake 2.
- It doesn't tell you which epsilon is right. The plot shows what privacy costs in accuracy. How much privacy people should get is
  for people to decide.
- The plot uses the true answers. If you tune your settings on private data that way, your choice can give something away. Use
  made-up data or old public data for that.

## Part 2, on your own

A made-up library has 1,500 members. It wants to publish three numbers about last year, and it asks you how much privacy
that takes.

The table is `part2/members.csv`, with one row for each member:

| Column | What it is |
|---|---|
| `member` | The member's number |
| `books` | How many books they borrowed last year |
| `kept_book` | `yes` if they ever kept a library book on purpose |

What the library told everybody before you opened the file: a typical member borrows one or two books a month, and a card has no
limit. Schools and reading clubs can have a card too. Like in Part 1, there can be things in the data that were put there on
purpose.

**Your job:** answer these three questions with differential privacy, and measure the error against epsilon for each.

| | Question | Tool |
|---|---|---|
| **Survey** | How many members ever kept a book on purpose? | Randomized response: every member answers for themselves |
| **Count** | How many members borrowed 40 books or more? | Laplace mechanism |
| **Sum** | How many books were borrowed in total? | Clipping, then the Laplace mechanism, with two limits: A and B |

The easiest way is to copy the programs from Part 1 into your `work` folder and change them there. Do this only once: copying
them again later replaces the ones you changed. In the lab:

```
cd ~
```
```
cp riders.py bias.py laplace.py sweep.py plot.py work/
```
```
cd work
```
```
ls
```

Open one with `nano`, for example `nano sweep.py`. Save with `Ctrl + O` and then **Enter**, and leave with `Ctrl + X`. You can also
open the `differential_privacy_lab/work` folder on your own computer and use any plain text editor (not Word).

![nano with a copy of sweep.py from the work folder open. Box 1 is the lines that work out the true values, box 2 is the inner loop with the releases, box 3 is the line that prints a row](images/13-edit.png)

Box **1** is the true values. Box **2** is the loop that makes the releases and writes down the misses. Box **3** prints one row of
the table. All three have to change, and so do the column names on line 12.

### Step A. Make your plan first

Write this down **before** you look at the `books` column. It's part of what you hand in.

1. What does "one person" mean here? Use the same meaning as in Part 1.
2. For each question: what's the most that one person can change the true answer?
3. Pick two limits for the sum, A and B. Make B at least four times A. Say why you picked them, using only what the library
   told everybody.
4. Pick at least seven epsilons, from 0.01 to 10, and how many trials you run at each one (1,000 is good).
5. What do you expect the four lines on your plot to look like? One sentence for each.

### Step B. Load the data

1. Change your `riders.py` so it reads `../part2/members.csv` and makes two lists: `books` (numbers) and `kept` (True or False).
2. Test it: run `python3`, then `from riders import books, kept` and `len(books), len(kept)`. You should get `(1500, 1500)`. Type
   `exit()` to leave.

### Step C. The survey

1. In your `sweep.py`, bring in `answer` and `estimate` from `bias.py`. You don't have to change `bias.py`.
2. For every trial, ask every member once, and turn the share of yes answers into an estimate. `bias_table.py` from Part 1 does the same
   thing for the riders: `nano ~/bias_table.py`.
3. Write down the average miss in percent of the true number, so it fits on one plot with the others.

<details>
<summary>Hint: percent of what?</summary>

`estimate` gives you a rate. The rate times the number of members is a number of members. The miss is how far that is from the
true number, and in percent it's `100 * miss / true number`. A miss can be more than 100 percent.

</details>

### Step D. The count and the sum

1. Release the count with `noisy_count`, and work out its average miss.
2. Release the sum with `noisy_sum`, once with limit A and once with limit B. Measure both against the **real** total, not the
   clipped one.

<details>
<summary>Hint: 40 or more has no top</summary>

`noisy_count` wants a low and a high. In Python, `float("inf")` is larger than every number.

</details>

<details>
<summary>Hint: NameError or ImportError</summary>

A `NameError` or an `ImportError` often means an old name is still in your copy. Look for `minutes` and `skipped`.

</details>

### Step E. The experiment and the plot

1. Make your `sweep.py` print five columns with exactly these names, and one row for each epsilon:
   `epsilon,survey_miss,count_miss,sum_a_miss,sum_b_miss`
2. Save the table: `python3 sweep.py | tee results.csv`
3. Change your `plot.py` so it draws all four lines with their own names, and saves `results.png`. In your `work` folder, the file
   name at the end of the program is just `"results.png"`.
4. Draw it: `python3 plot.py < results.csv`, and open `results.png` on your own computer.

### Step F. Is your code right?

A nice plot isn't proof. Test three things:

1. **The count against the formula.** You know the scale, so you know what the average miss should be, in members. Work it out for
   two of your epsilons and compare it with your table.
2. **The survey on average.** At one epsilon, take the average of 1,000 estimates (not of the misses). Where should it land?
   `~/repeat.py` shows how.
3. **The seed.** Run it all again with another seed. Which numbers change a little, and does anything you'd say about the plot change?

### Step G. Use it

1. For each of the four lines: what's the smallest epsilon on your list with an average miss of 5 percent or less? It's fine if the
   answer is "none".
2. Look at the two sum lines. Which limit is better at a small epsilon, and which one at a big epsilon? Why?
3. The library wants to publish all three numbers once. Pick an epsilon for each, and one of your limits. What does it spend in total?
4. The library now wants to publish the same three numbers every month from the same table, with new noise. What do you tell them?

**If you want more:** do the count or the sum in OpenDP, with `~/opendp_look.py` as your start. Its numbers are different on every run, so
compare averages and not single answers.

### Step H. Check your files

This is typed on your own computer, so type `exit` first:

```
docker compose exec dp check files
```

It says whether `work/results.csv` loads with the right columns, and whether `work/results.png` is a picture. It doesn't say
whether your answers are right.

### Your results

Copy these tables and fill them in. The plan:

| | Survey | Count | Sum, limit A | Sum, limit B |
|---|---|---|---|---|
| Who adds the noise | | | | |
| The most one person can change the true answer | | | | |
| Limit, and why | none | none | | |
| How you work out the noise (or the coin) from epsilon | | | | |
| Trials at each epsilon, and the seed | | | | |

The average miss, in percent of the true value:

| epsilon | Survey | Count | Sum, limit A | Sum, limit B |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

What you'd use:

| | Survey | Count | Sum, limit A | Sum, limit B |
|---|---|---|---|---|
| True value (only a lab knows this) | | | | |
| Smallest epsilon with a miss of 5% or less | | | | |
| Where the line goes flat, if it does | | | | |

### What your result does and doesn't prove

- It shows how far off your answers are on average, on this one table. One single release can be better or much worse.
- It doesn't prove that your code is private. For that you need the math, and a check that the code does what the math says.
- You measured with the true values. The library can't publish your plot and tables along with the numbers and still have the same
  promise.
- It doesn't tell the library which epsilon is right for its members.
- The library is made up, so the numbers say nothing about a real one.

## What to hand in

1. **A diagram** of the two ways to add noise, for the survey and for the count: who holds the true data, where the noise goes in, and
   what the public gets to see. Drawn by hand is fine.
2. **Your plan** from step A, and **the three tables** above, filled in.
3. **Your files:** `results.csv`, `results.png` and your changed programs, all from `differential_privacy_lab/work`.
4. **Short answers**, a few sentences each:
   - What does a yes in your survey tell somebody about one member, at the epsilon you picked?
   - Why does each of the four lines have the shape it has? Was it what you expected in step A?
   - What did your two limits cost, and how did you pick them without looking at the data?
   - What did your tests in step F show?
   - Which epsilons would you tell the library to use, what's the total, and what about every month?
   - How would you explain that total to a member who isn't good at math?

Your instructor tells you where and how to hand it in. If you do this on your own, keep it as your write-up.

## Stop the lab, and come back later

If you're still in the lab, type `exit`. Then, in the lab's folder:

```
docker compose down
```

**It worked if** the line for `differential-privacy-lab-dp-1` ends in `Removed`. Your `work` folder stays. On Windows and Mac
you can then quit Docker Desktop.

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/differential_privacy_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Run `docker compose exec dp bash`, and `cd work` for Part 2.

## Troubleshooting

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder. Run `cd ~/HumanBehaviorsPrivacy_Labs-main/differential_privacy_lab` |
| `docker: command not found` and the line starts with `lab@dp` | You're inside the lab. Commands that start with `docker` are typed on your own computer: type `exit` first |
| `service "dp" is not running` | Run step 4 again |
| `Version '...' for '...' was not found` while it builds | Debian changed a package in a way the lab didn't expect. Download the lab again (step 3) in case it was fixed |
| `no space left on device` | Free up disk space, then run step 4 again |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again |
| The check says `FAIL` for the work folder, or `Permission denied` when you save (Linux) | On your own computer, in the `differential_privacy_lab` folder, run `chmod -R a+rwX work`. A few lines with `Operation not permitted` are fine: those files were made by the lab, and you can already change them |
| `FileNotFoundError` with `riders.csv` in Part 2 | Your copy of `riders.py` still reads the old table. It's `../part2/members.csv` now, and you have to be in the `work` folder. Run `pwd`: it should say `/home/lab/work` |
| `FileNotFoundError` with `work/sweep.png` in Part 2 | You're in the `work` folder already. Change the file name at the end of your `plot.py` to `"results.png"` |
| `KeyError` in `plot.py` | The column names in `results.csv` and in your `plot.py` aren't the same |
| All your trials give the same number | The seed is inside your loop: mistake 3 |
| The program hangs, or takes minutes | Stop it with `Ctrl + C`. Try it with 100 trials first |
| The line starts with `>>>` and commands don't work | You're still in Python. Type `exit()` |
| You broke a program in Part 1 | `exit`, then `docker compose restart`. Everything outside `work` is new again |
| You broke a program in Part 2 | Copy it again: `cp ~/sweep.py ~/work/` (this replaces your copy) |

Still stuck? Copy the command you typed and everything it printed, and send that along with your question.

## Removing everything

**First copy your `work` folder** to somewhere else if you still need it. Then, in the lab's folder, this removes the lab's
container and image, and nothing else:

```
docker compose down --rmi local
```

Then delete the folder `HumanBehaviorsPrivacy_Labs-main` and the file `labs.zip` or `labs.tar.gz` from your home folder. Docker
also keeps a build cache. If you don't use Docker for anything else, `docker builder prune --all` frees that space, and you can
uninstall Docker Desktop like any other app.

## What each file is

| File | What it is |
|---|---|
| `compose.yaml` | How the lab's one container is started: no network, no ports, a read-only system |
| `setup/Dockerfile`, `setup/requirements.txt` | How the lab's image is built: Debian, Python, a plotting library, OpenDP and nano |
| `setup/start.sh` | Puts the programs and the tables in the home folder at every start |
| `setup/lab_check.py` | The checks of step 5, and `check files` for Part 2 |
| `setup/nanorc` | Settings of the text editor |
| `programs/riders.csv`, `riders.py`, `make_riders.py` | The riders of Part 1, the lines that load them, and the program that made them |
| `programs/coins.py`, `survey.py`, `repeat.py` | Two coins, one survey, and 1,000 surveys |
| `programs/bias.py`, `bias_table.py` | One coin for any epsilon, and the table of section 4 |
| `programs/laplace.py`, `bucket.py`, `clip.py` | The Laplace mechanism, the count, and the five limits |
| `programs/sweep.py`, `plot.py` | The experiment and its plot |
| `programs/mistake_budget.py`, `mistake_clip.py`, `mistake_seed.py` | The three mistakes |
| `programs/opendp_look.py` | The count and the sum in OpenDP |
| `programs/test_dp.py` | Compares the code with the formulas, 29 times. The check of step 5 runs it |
| `part2/members.csv` | The library members of Part 2 |
| `work/` | Your own files. The only folder that is kept |
| `images/` | The pictures in this guide |
