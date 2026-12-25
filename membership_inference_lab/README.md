# The membership inference lab

A made-up sleep clinic trains a small model on its patients. You get one patient's record, you ask the model about it, and
you try to work out if that patient was in the training data. This is called a **membership inference attack**. You measure
how good the attack is, train the model again with a defense called **differential privacy**, and attack it again.

After that you do the whole thing on your own, with a second table: people who called a made-up debt helpline.

**Time:** about 20 to 30 minutes to set up (mostly Docker), 60 minutes for Part 1, and 2 to 3 hours for Part 2.

You don't need to know Docker, the command line or machine learning, and only a little Python. Do the steps in order.
Every step says what you should see when it worked. If you see something else, go to [Troubleshooting](#troubleshooting)
before you go on.

> Everybody in these tables is made up. Attack your own models, to test them before you release them. Leave other people's
> services alone.

## Contents

- [What you learn](#what-you-learn)
- [What you need](#what-you-need)
- [Docker on your computer, or a virtual machine](#docker-on-your-computer-or-a-virtual-machine)
- [Step 1. Install Docker](#step-1-install-docker): [Windows](#windows), [Mac](#mac), [Linux](#linux)
- [Step 2. Open a terminal and check Docker](#step-2-open-a-terminal-and-check-docker)
- [Step 3. Download the lab](#step-3-download-the-lab)
- [Step 4. Start the lab](#step-4-start-the-lab)
- [Step 5. Check the lab, and open a picture](#step-5-check-the-lab-and-open-a-picture)
- [Step 6. Go into the lab](#step-6-go-into-the-lab)
- [Part 1, guided](#part-1-guided)
- [Part 2, on your own](#part-2-on-your-own)
- [What to hand in](#what-to-hand-in)
- [Stop the lab, and come back later](#stop-the-lab-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [What each file is](#what-each-file-is)
- [Where the ideas come from](#where-the-ideas-come-from)

## What you learn

- What **overfitting** is, and why a model that memorized you treats your record differently.
- How the **loss threshold attack** works. It's one comparison.
- How to measure an attack with a curve, and why the corner with few false alarms matters the most.
- What **DP-SGD** changes in the training, and what **epsilon** promises.
- What the defense costs, and why an attack that finds nothing doesn't prove that a model is private.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux. Docker Desktop asks for 8 GB of memory on Windows and 4 GB on a Mac. The lab itself uses less
  than half a GB.
- Free disk space: about 1 GB for the lab, plus what Docker itself needs (15 GB free is plenty for both).
- Internet for steps 1 to 4. The lab downloads about 100 MB, on top of Docker itself. After that it runs offline.
- On Windows: an administrator's password once, if WSL 2 (the part of Windows that Docker runs on) was never turned on.

You don't need a graphics card. Everything here is free for personal and classroom use.

The lab was tried on an Apple silicon Mac (macOS), with the Linux images for both processor types: `arm64`, and `amd64`
(what most Windows computers and Intel Macs use) in emulation. All the numbers came out the same on both. It was not tried
on a Windows computer: those steps come from Docker's own pages, read in December 2026. It was not tried in a virtual machine
or on a Linux computer either.

## Docker on your computer, or a virtual machine

There are two ways to run this lab. Pick one:

- **Docker on your computer** (steps 1 and 2 below). Best for most people.
- **A Linux virtual machine**, if you can't or don't want to run Docker on your computer. Follow
  [`VM_SETUP.md`](../VM_SETUP.md), which also downloads the labs. Then do everything inside the virtual machine: run
  `cd ~/HumanBehaviorsPrivacy_Labs-main/membership_inference_lab` and go on here with [step 4](#step-4-start-the-lab).

What is different for this lab in a virtual machine:

- The memory and disk size that `VM_SETUP.md` tells you to use are more than enough.
- The lab trains hundreds of small models, four at a time. With 2 processors in the virtual machine, the long programs take
  about twice as long as this guide says. If your computer has 8 processors or more, give it 4.
- There is no web page to open, so there is no address or port. You do look at pictures. Open them inside the virtual
  machine, with the **Linux** command in step 5.
- Your work is saved in the virtual machine, in `membership_inference_lab/work`. Copy it to your own computer before you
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
cd ~/HumanBehaviorsPrivacy_Labs-main/membership_inference_lab
```
```
ls
```

**It worked if** the list has `compose.yaml`, `images`, `part2`, `programs`, `README.md`, `setup` and `work`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/membership_inference_lab` line again first.

## Step 4. Start the lab

**Linux only** (also in a virtual machine), run this first. It lets the lab save pictures in your `work` folder, whatever
your user number is. There is no answer when it worked:

```
chmod a+rwx work
```

**On every computer:**

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It takes one to five minutes, depending on your internet, and prints a
lot of text. Leave the window open and wait for the prompt to come back.

**It worked if** the last lines say **Healthy** for `membership-inference-lab-ml-1` and there is no line with `Error`. (The
picture is from a second start. The first time the numbers on the right are much bigger.)

![A terminal after docker compose up: the last lines say the container membership-inference-lab-ml-1 is Healthy](images/01-start.png)

## Step 5. Check the lab, and open a picture

```
docker compose exec ml check
```

It trains two models to see if everything works, so give it a minute.

**It worked if** you see this:

```
== the lab works
PASS  the table of Part 1 is the same as in this guide
PASS  the lab's own 17 tests pass
PASS  a model can be trained, and gets the same numbers as in this guide
PASS  the attack gets the same numbers as in this guide
PASS  the lab can save pictures in your work folder
PASS  part2/helpline.csv loads: 1,000 people, 40 columns and an answer
== the lab is cut off
PASS  the lab cannot reach the internet
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab has no route out
all checks passed
```

![The check in a terminal: ten lines that start with PASS, then all checks passed](images/02-check.png)

The lab can't show pictures itself. It saves them in the `work` folder on your own computer, and you open them there. The check
already made one. Open the folder it's in, with the line for your computer:

| Your computer | Command |
|---|---|
| Windows | `explorer work\plots_part1` |
| Mac | `open work/plots_part1` |
| Linux | `xdg-open work/plots_part1` |

Double-click `losses.png`.

**It worked if** you see two rows of bars, one green and one red. You find out what they mean in Part 1. Leave the folder
open, because more pictures will land in it. (No window on Linux? Open your file manager and go to
`HumanBehaviorsPrivacy_Labs-main`, `membership_inference_lab`, `work`, `plots_part1`.)

## Step 6. Go into the lab

So far you typed on your own computer. This command takes you into the lab's own small Linux system:

```
docker compose exec ml bash
```

The start of the line changes to `student@ml:/lab$`. From now on, everything you type runs in the lab. List what is there:

```
ls
```

**It worked if** you see the table `clinic.csv`, the lab's Python programs, and the folders `part2` and `work`.

![A terminal inside the lab: the prompt is student@ml:/lab and ls shows the table, the programs and the folders part2 and work](images/03-inside.png)

Three things to know:

- **Read a program** with `nano`, for example `nano attack.py`. Move with the arrow keys. Leave with `Ctrl + X`. If it asks
  to save and you didn't mean to change anything, press `N`.
- **Leave the lab** with `exit`. Come back in with `docker compose exec ml bash`.
- **Only the `work` folder is kept.** It's a real folder on your computer (`membership_inference_lab/work`). Everything else in
  the lab is put back to new every time the lab starts, so you can't break anything.

## Part 1, guided

The story: a made-up sleep clinic has 2,000 patients. It trains a model that says who will come back within a year, and it
wants to let other people use the model. If somebody can tell that your record trained this model, they know you were a patient
at a sleep clinic. Maybe you don't want your boss to know that.

Your attacker has three things: one person's whole record, the correct answer for that person, and whatever the model says
about them. In this lab they already know that you were a patient, and that's on purpose. When you test your own model, you
want an attacker who knows too much, and not too little.

Type each command in the lab, at the `student@ml:/lab$` prompt. The `1` at the end of some commands is the **seed**: the same
seed gives the same random numbers. So your numbers should be the same as the ones here.

### 1. Look at the data

```
head -5 clinic.csv
```
```
tail -n +2 clinic.csv | wc -l
```

**What you should see:** 12 columns about each person (age, hours of sleep, nights they snore, and so on), and then
`came_back`. It's a 1 if the patient came back within a year, and a 0 if they didn't. There are `2000` patients.

![The first rows of clinic.csv, with a box around the last column, came_back, and the number of patients: 2000](images/04-data.png)

Who goes into the training set? The code flips a coin for every patient:

```
tail -3 clinic.py
```

**What it means:** with heads the model learns from you, and with tails you're left out. We call them **members** and
**outsiders**. They're the same kind of people. The only difference is that the model has seen one group and not the other.

### 2. Train a model that remembers too much

Read the training first (`Ctrl + X` to leave):

```
nano train.py
```

It's a loop. Every step picks about 50 people at random. The line that starts with `pull` has one row for each of them, and it
says how that person wants to change the model. That's called a **gradient**. Then all the pulls get added up, and the model
moves a little bit. Remember those lines, because that's where the defense is going to go.

Now train it way too long on purpose. It's 20,000 steps, so the model sees each person about 1,000 times:

```
python3 overfit.py 1
```

**What you should see:** 1,002 people in the training set, and the model is right about **100%** of them. 998 people were left
out, and it's right about **65%** of those.

![The training result: right about 100 percent of the people in the training set, and 65 percent of the people left out](images/05-overfit.png)

**What it means:** that gap is **overfitting**. We put some luck into this data, so even a perfect model would only be right
about 75 out of 100 people. To get to 100 percent on the members, the model had to memorize some of them. And if it memorized
you, it acts differently when your record shows up again.

### 3. Attack: one comparison

You need one number for each person: the **loss**. It says how far the model's answer is from the correct one. If the model is
sure and right, your loss is close to zero. If it's sure and wrong, your loss is high.

```
head -15 attack.py
```
```
python3 attack.py 1
```

**What you should see:** the threshold is a loss of 0.0106. The attack says "member" for **750 of 1002** people in the training
set (75%), and also for **514 of 998** people who were left out (52%).

![The attack: 750 of 1002 members are called members, and so are 514 of 998 outsiders](images/06-attack.png)

**What it means:** the whole attack is the line `return loss(model, x, y) < threshold`. The attacker can't use the list of
members, because that's what they want to find out. So the threshold is the average loss on the training set, and we say
that the clinic posted that number next to its model.

The attack is right about 1,234 of 2,000 people (750 members and the other 484 outsiders). That's about 62 percent, and flipping
a coin gets you about 50. So the model does give something away. But it called 1,264 people members, and 514 of them weren't.
If you picked one of those names, you'd be wrong about 4 times out of 10.

Now open `losses.png` in the `plots_part1` folder on your own computer, like in step 5:

![Two rows of bars, members on top and outsiders below, from a low loss on the left to a high loss on the right. Both have a tall bar on the far left, and only the outsiders have many bars on the far right](images/07-losses.png)

Members are on top, and outsiders are below. Look at the tall bar on the far left (**1**). It's there for both, because some people
are easy even if the model has never seen them. Then look at the far right (**2**). There are 367 outsiders with a higher loss
than any member. So with this model a high loss tells you a lot: you almost certainly weren't in the training data. But a low
loss doesn't prove that you were.

### 4. Measure the attack at every threshold

That was one threshold. If you raise it, you catch more members, and you accuse more outsiders. So you always need two numbers:

- the share of members you catch: the **true positive rate**
- the share of outsiders you accuse by mistake: the **false positive rate**

Try every threshold, draw one number against the other, and you get an **ROC curve**. If you're just guessing, it's a straight
line. The **area under the curve** is how often a random member has a lower loss than a random outsider. Guessing gets you 0.50,
and a perfect attack gets you 1.

```
python3 roc.py 1
```

**What you should see:**

```
Area under the curve: 0.62   (guessing: 0.50)
Wrong about  60% of outsiders: catches  99.5% of members
Wrong about  10% of outsiders: catches   8.9% of members
Wrong about   1% of outsiders: catches   0.6% of members
Picture: work/plots_part1/roc.png
```

Open `roc.png` too:

![The ROC curve. On the left the whole curve: it follows the guessing line for the first third and then climbs above it. On the right the corner with few false alarms: the curve stays near the guessing line](images/08-roc.png)

**What it means:** look at the corner on the right. When you're wrong about only 1 percent of the outsiders (about 10 people),
you catch 0.6 percent of the members. That's about 6 people, and guessing would get you about 10. So this attack can't point at
one person and be right. What it does well is the opposite. If you accept 60 percent false alarms, it catches 99.5 percent of the
members, so you can clear the other 40 percent of the outsiders and only lose about 5 members.

That corner matters the most. An attack that is a little better than guessing on average doesn't hurt you much. An attack that is
sure about a few people hurts those people. (We stop at 1 percent, because 0.1 percent of 998 outsiders is one person, and you
can't measure anything with one person.)

### 5. Train it again with DP-SGD

**Differential privacy** changes the training, so that no single person can leave much of a mark on the model. Compare the two
training files. A line that starts with `>` is only in the new one:

```
diff train.py dp_train.py
```

![The difference between the two training files. Box 1 is the limit on each person's pull, box 2 is the noise](images/09-diff.png)

**What it means:** there are two changes.

1. **A limit.** If you pull harder than 1, your pull is scaled down to 1. That's called **clipping**.
2. **Noise.** After the pulls are added up, the code puts random numbers on top, so it's hard to pick out what one person did.

How much noise? That depends on the promise, and the promise is a number called **epsilon**. It limits how much any result can
change when one person's record is added or taken out. With epsilon 1, having you in the data makes any result at most about 2.7
times more likely. With epsilon 8, that's almost 3,000 times. There is also **delta**, a tiny allowance for when the promise fails.
It should be below 1 divided by the number of records. We set it to 1 in 100,000.

Every training step uses up some of the promise. So you need something that keeps count, and that's called an **accountant**.
This one is from Google:

```
python3 epsilon.py
```
```
python3 private.py 1
```

**What you should see:** the noise for a long training (20,000 steps) and for a short one (300 steps), and then six models. The
second command takes about 15 seconds or more.

![The noise for epsilon 8 and epsilon 1, then six models with how often each is right about members and about people left out](images/10-private.png)

| Right about people | In the training set | Left out |
|---|---|---|
| long, no privacy | 100% | 65% |
| long, epsilon 8 | 72% | 65% |
| long, epsilon 1 | 64% | 63% |
| short, no privacy | 76% | 75% |
| short, epsilon 8 | 77% | 75% |
| short, epsilon 1 | 75% | 72% |

**What it means:** a stricter promise needs more noise (4.58 for epsilon 8, and 28.63 for epsilon 1 in the long training). Training
longer needs more noise too. And in the long models with privacy, the gap between members and outsiders is a lot smaller: 7 points with
epsilon 8 and 1 point with epsilon 1. It was 35.

Why is there a short training? If you stop early, the model also memorizes less. You want to keep those two apart, so you can
tell which one helped.

### 6. The same attack, 20 times on each model

One run can just be lucky. This does everything 20 times, with new coin flips, a new random start and new noise. That's 120
models, and it takes about a minute, or a few minutes on a slower computer. A row appears when it's done:

```
python3 compare.py
```

**What you should see:**

| Average of 20 | Right about people left out | Area under the curve | Members caught at 1% wrong | Ceiling for any attack |
|---|---|---|---|---|
| long, no privacy | 65% | 0.64 | 1.1% | none |
| long, epsilon 8 | 68% | 0.53 | 1.0% | 99.97% |
| long, epsilon 1 | 63% | 0.51 | 1.0% | 2.72% |
| short, no privacy | 75% | 0.51 | 1.2% | none |
| short, epsilon 8 | 75% | 0.51 | 1.1% | 99.97% |
| short, epsilon 1 | 74% | 0.51 | 1.1% | 2.72% |

The numbers in parentheses on your screen are the lowest and the highest of the 20.

![The output of compare.py: six models, each with the average and the lowest and highest of 20 repeats](images/11-compare.png)

Open `compare.png`:

![Six small ROC curves. Only the first, long with no privacy, bends clearly away from the guessing line](images/12-compare-plot.png)

**What it means:**

- **The defense works.** Compare the three long models, because they only differ in the privacy. The area goes from 0.64 to 0.53 and
  0.51. That's close to guessing.
- **Here, stopping early did about as much.** The short model without privacy is at 0.51 too. But stopping early doesn't promise you
  anything. You know what this attack gets, and you don't know what the next one gets.
- **Look at the area and the corner.** At 1% wrong, all six are at about 1 percent. If you only looked at that column, you'd think the
  defense did nothing.
- **The ceiling is math.** Differential privacy puts a limit on every attack, on average, also on the ones nobody has thought of yet.
  With epsilon 1, no attack that's wrong about 1 percent of the outsiders can catch more than 2.72 percent of the members. With
  epsilon 8 it's 99.97 percent, so in that corner it promises you almost nothing.

What did the privacy cost? The short models are right about 75, 75 and 74 percent. One point is small, so compare the runs one by one.
This trains the same models again, so it takes about as long as the last command:

```
python3 details.py
```

**What you should see:** in the last lines, `short, epsilon 1` is worse than no privacy in **16 of 20 runs**, by 1.1 points on average.
So the cost is small here, but it's not just luck. (The first lines are the numbers behind `losses.png` and `roc.png`.)

### 7. A stronger attack

Our attack was simple. If it finds nothing, maybe the model is private, or maybe the attack is just weak. So here is a stronger one.
Remember the people who are easy, even for a model that never saw them? This attacker trains 20 models of their own, and about half of
those never saw you. If the real model does a lot better on you than they do, that's a hint you were in there.

This attacker needs a lot more: all 2,000 records with the correct answers, and how the model was trained. It takes one and a half
minutes or more:

```
python3 stronger.py
```

**What you should see:**

| Average of 20 | Area: threshold, stronger | Stronger one ahead in | Caught at 1% wrong: threshold, stronger | Stronger one ahead in |
|---|---|---|---|---|
| long, no privacy | 0.64, 0.66 | 20 of 20 | 1.1%, 1.8% | 18 of 20 |
| long, epsilon 8 | 0.53, 0.53 | 15 of 20 | 1.0%, 1.3% | 13 of 20 |
| long, epsilon 1 | 0.51, 0.51 | 13 of 20 | 1.0%, 1.0% | 11 of 20 |
| short, no privacy | 0.51, 0.53 | 19 of 20 | 1.2%, 1.2% | 13 of 20 |
| short, epsilon 8 | 0.51, 0.53 | 19 of 20 | 1.1%, 1.2% | 9 of 20 |
| short, epsilon 1 | 0.51, 0.51 | 14 of 20 | 1.1%, 1.3% | 11 of 20 |

![The output of stronger.py: the area and the members caught for the threshold attack and the stronger attack, and in how many of 20 runs the stronger one was ahead](images/13-stronger.png)

**What it means:** on `long, no privacy` the area goes from 0.64 to 0.66, and at 1% wrong the attack catches 1.8 percent in place of 1.1. On
`short, no privacy`, the model that looked fine, the area goes from 0.51 to 0.53, and the stronger attack is ahead in 19 of 20 runs. So the
simple attack missed something. With epsilon 1, both attacks stay at 0.51.

### What Part 1 does and doesn't prove

- It proves that this overfitted model gives something away about who trained it, and that DP-SGD took that down to about guessing for
  these two attacks.
- It doesn't prove that a model is private. We ran two attacks, and there are much better ones. Only the ceiling covers the attacks
  you didn't run.
- An average can hide one person. These numbers don't tell you that any one patient is safe.
- Epsilon covers one patient's record in one training run. It doesn't cover the average loss that the clinic posted, or the settings
  you tried before you picked one.
- The noise comes from an ordinary random number generator. That's fine for learning. For a real release, use a library that people
  maintain.
- The clinic is made up, and the pattern in it is easy. Another table can behave very differently.

## Part 2, on your own

A made-up debt helpline keeps a table of 1,000 people who called. It trained a model that says who will keep to their payment plan
for six months, and it wants to share the model with other helplines. If somebody can tell that your record was in there, they
know that you called about debt.

The files are in the `part2` folder:

| File | What it is |
|---|---|
| `helpline.csv` | 1,000 people. `age`, `own_business` (1 if they run a business of their own), 38 questions with an answer from 0 (never) to 4 (always), and `kept_plan` (1 or 0), which is what the model has to predict |
| `columns.csv` | For each column: the lowest value, the highest value, and what it means |
| `group.py` | The same attack, measured on one group of people at a time |

Like in Part 1 the data is made up, and there can be patterns in it that were put there on purpose. It's another table, so don't
expect the answers from Part 1. Measure.

**Your job:** find out how much the helpline's model gives away, train it again with differential privacy, and say which model
you'd share.

Copy the programs into your `work` folder and change them there. Do this only once: copying them again later replaces the ones
you changed. In the lab:

```
cp /lab/*.py /lab/part2/group.py /lab/work/
```
```
cd /lab/work
```
```
ls
```

From now on, stay in `/lab/work`. The programs there save their pictures in `work/plots_part2`, so the ones from Part 1 stay.

### Step A. Set up the programs for the new table

Look at both tables first, with `nano /lab/part2/columns.csv` and `nano /lab/part2/helpline.csv`. Then change four files. Open
each one with `nano`, for example `nano clinic.py`. Save with `Ctrl + O` and then **Enter**, and leave with `Ctrl + X`. You can also open the
`membership_inference_lab/work` folder on your own computer and use any plain text editor (not Word).

![nano with a copy of clinic.py from the work folder open. Box 1 is the two lines with the lowest and highest values, box 2 is the line that loads the table](images/14-edit.png)

1. `clinic.py`, box **1**: `LOW` and `HIGH` are the lowest and highest value of each column. The new ones are in `columns.csv`.
2. `clinic.py`, box **2**: this is where the table is loaded. The new one is `/lab/part2/helpline.csv`.
3. `model.py`: `IN` is how many numbers the model gets about one person. Count the columns, without the answer.
4. `train.py` **and** `dp_train.py`: `SHARE` is the chance that a member is in a step, and `BATCH` is how many people that is on average. The
   training set is smaller now. Leave `SHARE` as it is, work out the new `BATCH`, and put the same number in both files.

Then check it. This is typed on your own computer, so open a second terminal in the lab's folder (see step 3), or type `exit` first:

```
docker compose exec ml check files
```

**It worked if** the first five lines say `PASS`. The lines about pictures and text files say `FAIL` until you've made them in the
steps below. The check doesn't say whether your answers are right. (If you left the lab, come back in with `docker compose exec ml bash`,
and then `cd /lab/work`.)

<details>
<summary>Hint: 40 lowest and highest values without typing them</summary>

NumPy can read two columns of `columns.csv` straight into the two names:

```python
LOW, HIGH = np.loadtxt("/lab/part2/columns.csv", delimiter=",", skiprows=1, usecols=(1, 2)).T
```

</details>

<details>
<summary>Hint: BATCH</summary>

In Part 1 there were 2,000 people. Half of them are in the training set, and 0.05 x 1,000 = 50.

</details>

### Step B. Overfit a model and attack it

1. Run `python3 overfit.py 1`, `python3 attack.py 1` and `python3 roc.py 1`.
2. Fill in the first results table below.
3. Open `losses.png` and `roc.png` in `work/plots_part2`. Write down what is different from Part 1, in two or three sentences.
4. How many outsiders is 1 percent here? Write down what that means for how sure you can be about the corner of the curve.

### Step C. Choose your short training and your two promises

You compare six models again: a long and a short training, each with no privacy and with two values of epsilon.

1. **The long one** stays at 20,000 steps.
2. **The short one:** 300 steps was right for the clinic. Is it right here? Train without privacy for a few different lengths, and look at how often
   the model is right about the people left out. Pick the length where that stops going up.
3. **Two values of epsilon:** pick one of 1 or lower, and one between 2 and 10. Write down why.
4. Put your choices in `private.py` (`SHORT` and `MODELS`). To see the noise for your choices, change the numbers in the last lines of
   `epsilon.py` too, and run it.
5. Write down every length and every epsilon you tried, also the ones you didn't pick.

<details>
<summary>Hint: try a few lengths</summary>

Save this in the `work` folder as `lengths.py`, and run it with `python3 lengths.py`. It takes the average of five runs:

```python
import numpy as np
from clinic import load
from model import ask
from private import build

x, y = load()
for steps in (30, 100, 300, 1000, 3000):
    right = []
    for seed in range(101, 106):
        model, inside = build(steps, None, seed)
        right.append(((ask(model, x) > 0) == y)[~inside].mean())
    print(steps, f"{np.mean(right):.1%}")
```

</details>

<details>
<summary>Hint: where epsilon goes</summary>

In `private.py`, the line with `MODELS` ends in `(None, 8, 1)`. `None` is no privacy. Leave that one first, because the other programs compare with it.

</details>

### Step D. The same attack, 20 times

These programs take one to five minutes each. `tee` shows the text and also saves it in a file:

```
python3 compare.py | tee compare.txt
```
```
python3 details.py | tee details.txt
```

1. Fill in the second results table.
2. Open `compare.png`. Which curves bend away from the guessing line, and where: on the left, or later?
3. Compare the three long models with each other, and then the three short ones. What did privacy change about the attack, and what did it cost?

### Step E. The stronger attack

```
python3 stronger.py | tee stronger.txt
```

1. Add the numbers to the second table.
2. Put the two attacks next to each other, model by model. Does this change what you'd tell the helpline after step D? Why, or why not?

### Step F. Is it the same for everybody?

```
python3 group.py | tee group.txt
```

This splits the people in two: the ones with a business of their own (the group), and the rest. It runs the threshold attack on each part.

1. Add the numbers to the second table.
2. Is one part more exposed than the other? Is the model as good for both? Say what could be the reason.
3. How many people are in the group, and about how many of them are left out in one run? Say what that does to how sure you can be.

### Step G. Decide

1. Which of your six models would you share, or none of them? Use the accuracy, both attacks, the ceiling and the group.
2. Write the note that goes with it, in at most ten lines: the data, the model, both attacks, where the threshold came from, how many runs, the
   average with the lowest and highest, epsilon and delta and what they cover, and what you didn't test.
3. Run `docker compose exec ml check files` on your own computer again. Now every line should say `PASS`.

### Your results

Copy these tables and fill them in.

**One overfitted model (seed 1):**

| | Members | Outsiders |
|---|---|---|
| How many people | | |
| The model is right about | | |
| Called "member" by the attack | | |

| | |
|---|---|
| Threshold | |
| The attack is right about (share of all people) | |
| Of the people it calls members, wrong about | |
| Area under the curve | |
| Members caught at 60%, 10% and 1% wrong | |
| 1% of the outsiders is how many people | |

**Six models, averages of 20:**

| | Long, no privacy | Long, epsilon __ | Long, epsilon __ | Short, no privacy | Short, epsilon __ | Short, epsilon __ |
|---|---|---|---|---|---|---|
| Steps | 20,000 | 20,000 | 20,000 | | | |
| Noise | none | | | none | | |
| Right about people left out (lowest to highest) | | | | | | |
| Right less often than with no privacy, in how many of 20 runs | | | | | | |
| Threshold attack: area (lowest to highest) | | | | | | |
| Threshold attack: caught at 1% wrong | | | | | | |
| Stronger attack: area | | | | | | |
| Stronger attack: caught at 1% wrong | | | | | | |
| Ceiling at 1% wrong | none | | | none | | |
| The group: right about people left out | | | | | | |
| The rest: right about people left out | | | | | | |
| The group: area | | | | | | |
| The rest: area | | | | | | |

**Everything you tried:**

| Steps | Epsilon | Right about people left out | Did you pick it, and why? |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

### What your result does and doesn't prove

- It shows what two attacks get out of six models on this one table. A better attack can get more. Only the ceiling covers the attacks you didn't run,
  and it's an average.
- The 20 runs use the same 1,000 people. The spread shows the luck in the coin flips and the training. It doesn't show what happens with another
  helpline's callers.
- The outsiders are also the people you test the model on, and you picked your short training by looking at them. So your accuracy can look a little
  better than it is. And your epsilon doesn't cover that you looked.
- Your attacker knew the whole record and the correct answer. An attacker who knows less will do worse on the same model.
- The helpline is made up, so the numbers say nothing about a real one.

## What to hand in

1. **A diagram** of the attack: the people, the coin flip, the model, what the attacker has, and where the limit and the noise go in. Drawn by
   hand is fine.
2. **The tables** above, filled in.
3. **Your files:** the programs you changed, `compare.txt`, `details.txt`, `stronger.txt`, `group.txt` and the pictures in `plots_part2`, all from
   `membership_inference_lab/work`.
4. **Your note** from step G.
5. **Short answers**, a few sentences each:
   - What did you change in the programs, and how did you work out `BATCH`?
   - Which answers from Part 1 still hold for the helpline, and which ones don't? Why could that be?
   - Would you call the short model without privacy safe? What do you base that on?
   - Did your stricter epsilon cost anything? If it did, what, and for whom?
   - For the same steps and the same epsilon, the noise is the same number as in Part 1. Does it do the same to this model? Why, or why not?
   - Say an attack finds nothing on a model. What can you say about that model, and what can't you say?

Your instructor tells you where and how to hand it in. If you do this on your own, keep it as your write-up.

## Stop the lab, and come back later

If you're still in the lab, type `exit`. Then, in the lab's folder:

```
docker compose down
```

**It worked if** the line for `membership-inference-lab-ml-1` ends in `Removed`. Your `work` folder stays, with your programs and
pictures. On Windows and Mac you can then quit Docker Desktop.

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/membership_inference_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Run `docker compose exec ml bash`, and `cd /lab/work` for Part 2.

## Troubleshooting

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder, or you're still inside the lab. Type `exit` if the line starts with `student@ml`, then run `cd ~/HumanBehaviorsPrivacy_Labs-main/membership_inference_lab` |
| `docker: command not found` and the line starts with `student@ml` | You're inside the lab. Commands that start with `docker` are typed on your own computer: type `exit` first |
| `service "ml" is not running` | Run step 4 again |
| `Version '...' for '...' was not found` while it builds | Debian changed a package in a way the lab didn't expect. Download the lab again (step 3) in case it was fixed |
| `no space left on device` | Free up disk space, then run step 4 again |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again |
| `PermissionError` with `plots_part1`, `Permission denied` when you save, or the check says `FAIL` for the work folder (Linux) | On your own computer, in the `membership_inference_lab` folder, run `chmod a+rwx work` |
| A number is different from this guide | Did you type the `1` at the end? Did you change a program in `/lab`? `exit`, run `docker compose restart`, and try again. If only the last digit is different, that can be your processor, and you can go on |
| It looks stuck after `compare.py`, `details.py`, `stronger.py` or `group.py` | They train a lot of models, and a row only shows up when it's done. On a slower computer, one row can take a few minutes. To stop, press `Ctrl + C` (it prints a long error text, and that's fine) |
| Part 2: `matmul`, `cannot reshape` or `could not be broadcast` in a `ValueError` | The number of columns doesn't fit. Check `LOW`, `HIGH` and `IN` with `docker compose exec ml check files` |
| Part 2: it still says 1,002 and 998 people | You're running the programs of Part 1, or `clinic.py` still loads the old table. Run `pwd`: it should say `/lab/work` |
| You broke a program in Part 1 | `exit`, then `docker compose restart`. Everything outside `work` is new again |
| You broke a program in Part 2 | Copy it again, for example `cp /lab/model.py /lab/work/` (this replaces your copy) |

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
| `setup/Dockerfile`, `setup/requirements.txt` | How the lab's image is built: Debian, Python, NumPy, matplotlib, Google's accountant and nano |
| `setup/start.sh` | Puts the programs and the tables in `/lab` at every start |
| `setup/lab_check.py` | The checks of step 5, and `check files` for Part 2 |
| `setup/nanorc` | Settings of the text editor |
| `programs/make_data.py` | Makes the clinic's table. The same seed always gives the same table |
| `programs/clinic.py` | Loads the table and flips the coins |
| `programs/model.py` | The model: a small neural network in plain NumPy |
| `programs/train.py`, `dp_train.py` | The training, without and with differential privacy |
| `programs/overfit.py`, `attack.py`, `roc.py` | Train too long, attack, and measure at every threshold |
| `programs/epsilon.py`, `private.py` | The noise for a promise, and the six models |
| `programs/compare.py`, `details.py`, `stronger.py` | The attack 20 times, the runs one by one, and the stronger attack |
| `programs/plots.py` | Draws the pictures |
| `programs/test_lab.py` | 17 tests of the lab's own math. Run it with `python3 test_lab.py` if you're curious |
| `part2/` | The table of Part 2, what its columns mean, and the program for one group |
| `work/` | Your own files and pictures. The only folder that is kept |
| `images/` | The pictures in this guide |

## Where the ideas come from

You don't need these for the lab. They're the papers behind it, if you want to know more:

- The threshold attack: Yeom and others, [Privacy Risk in Machine Learning](https://arxiv.org/abs/1709.01604), 2018
- Why you look at the corner with few false alarms: Carlini and others,
  [Membership Inference Attacks From First Principles](https://arxiv.org/abs/2112.03570), 2022
- DP-SGD: Abadi and others, [Deep Learning with Differential Privacy](https://arxiv.org/abs/1607.00133), 2016
- How to judge a promise like epsilon: NIST,
  [Guidelines for Evaluating Differential Privacy Guarantees](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf), 2025
