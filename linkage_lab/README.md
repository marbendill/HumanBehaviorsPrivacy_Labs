# The linkage lab

A made-up town wants to publish a table about its staff support program. The names are taken out, so it looks
anonymous. You join it with a public list of runners and put names back on the records. Then you take detail out until
the table passes a rule called k-anonymity, measure what that cost, and attack it again.

After that you do the whole thing on your own, with two new tables from another made-up town.

**Time:** about 20 to 30 minutes to set up (mostly Docker), 45 minutes for Part 1, and 2 to 3 hours for Part 2.

You don't need to know Docker, the command line or much Python. Do the steps in order. Every step says what you should
see when it worked. If you see something else, go to [Troubleshooting](#troubleshooting) before you go on.

> Everybody in these tables is made up. Don't try this on a real release about real people. Use made-up data like
> this, or your own data before it goes out.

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

- How a **linkage attack** works: two tables, joined on the columns they share.
- Why a match is only a claim, and how some of the names come out wrong.
- How to measure **k**, and how to raise it by **generalizing** (say less) and **suppressing** (leave out).
- How to measure what that costs, with a score and with a real question.
- What k doesn't cover: the sensitive column, the columns you didn't count, and a second release.

## What you need

- A computer with 64-bit Windows 10 (22H2) or Windows 11 (23H2 or newer), a Mac with one of the three newest macOS
  versions, or 64-bit Linux. Docker Desktop asks for 8 GB of memory on Windows and 4 GB on a Mac. The lab itself uses very little.
- Free disk space: about 1 GB for the lab, plus what Docker itself needs (15 GB free is plenty for both).
- Internet for steps 1 to 4. The lab downloads about 70 MB, on top of Docker itself. After that it runs offline.
- An account that is allowed to install software on the computer.

Everything here is free for personal and classroom use.

The lab was tried on an Apple silicon Mac (macOS), with the Linux images for both processor types: `arm64`, and `amd64`
(what most Windows computers and Intel Macs use) in emulation. It was not tried on a Windows computer: those steps come
from Docker's own pages, read in December 2026.

## Docker on your computer, or a virtual machine

There are two ways to run this lab. Pick one:

- **Docker on your computer** (steps 1 and 2 below). Best for most people.
- **A Linux virtual machine**, if you can't or don't want to run Docker on your computer. Follow
  [`VM_SETUP.md`](../VM_SETUP.md), which also downloads the labs. Then do everything inside the virtual machine: run
  `cd ~/HumanBehaviorsPrivacy_Labs-main/linkage_lab` and go on here with [step 4](#step-4-start-the-lab).

What is different for this lab in a virtual machine:

- It's a small lab. The memory and disk size that `VM_SETUP.md` tells you to use are more than enough.
- You only need a terminal. There is no web page to open, so there is no address or port to set up.
- Your work is saved in the virtual machine, in `linkage_lab/work`. Copy it to your own computer before you delete the
  virtual machine.

## Step 1. Install Docker

Already have Docker? Go to [step 2](#step-2-open-a-terminal-and-check-docker).

### Windows

1. Find out which processor you have: click **Start**, type `About your PC`, press **Enter** and read the line
   **System type**. It says **x64-based processor** (most computers) or **ARM-based processor**.
2. Open <https://docs.docker.com/desktop/setup/install/windows-install/> and click the download button for that
   processor: **x86_64** for x64, **Arm** for ARM.
3. Open your **Downloads** folder and double-click **Docker Desktop Installer**. When Windows asks if the app may
   make changes, click **Yes**.
4. If it asks whether to install for you only or for all users, choose **for you only**. If you are asked about
   **WSL 2**, leave it selected. Click **OK** and wait for the install to finish.
5. Click the button it ends with (**Close and restart**, **Close and log out** or **Close**). If the computer
   restarts, sign in again.
6. Click **Start**, type `Docker Desktop` and press **Enter**. Read the agreement and accept it if you agree.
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
5. Read the agreement and accept it if you agree. Choose the recommended settings and type your Mac password if it
   asks. You can skip signing in and skip any survey.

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
cd ~/HumanBehaviorsPrivacy_Labs-main/linkage_lab
```
```
ls
```

**It worked if** the list has `compose.yaml`, `images`, `part2`, `programs`, `README.md`, `setup` and `work`.

> Every `docker compose` command below has to run in this folder. If you open a new terminal, run the
> `cd ~/HumanBehaviorsPrivacy_Labs-main/linkage_lab` line again first.

## Step 4. Start the lab

```
docker compose up -d --build --wait
```

The first time, this downloads and builds the lab. It takes one to five minutes, depending on your internet, and prints a
lot of text. Leave the window open and wait for the prompt to come back.

**It worked if** the last lines say **Healthy** for `linkage-lab-linkage-1` and there is no line with `Error`. (The picture is from a second start. The first
time the numbers on the right are much bigger.)

![A terminal after docker compose up: the last lines say the container linkage-lab-linkage-1 is Healthy](images/01-start.png)

## Step 5. Check the lab

```
docker compose exec linkage check
```

**It worked if** you see this:

```
== the lab works
PASS  the tables of Part 1 are the same as in this guide
PASS  the attack finds 49 matches, one record to one name
PASS  a safer release can be made and measured
PASS  part2/clinic.csv loads: 240 rows
PASS  part2/cleanup.csv loads: 260 rows
PASS  the lab can save files in your work folder
== the lab is cut off
PASS  the lab cannot reach the internet
PASS  the name example.com does not exist in the lab
PASS  the name host.docker.internal does not exist in the lab
PASS  the lab has no route out
all checks passed
```

![The check in a terminal: ten lines that start with PASS, then all checks passed](images/02-check.png)

## Step 6. Go into the lab

So far you typed on your own computer. This command takes you into the lab's own small Linux system:

```
docker compose exec linkage bash
```

The start of the line changes to `lab@linkage:~$`. From now on, everything you type runs in the lab. List what is there:

```
ls
```

**It worked if** you see the lab's Python programs, three tables (`release.csv`, `runners.csv`, `answer_key.csv`) and the
folders `part2` and `work`.

![A terminal inside the lab: the prompt is lab@linkage and ls shows the programs, the tables and the folders part2 and work](images/03-inside.png)

Three things to know:

- **Read a program** with `nano`, for example `nano attack.py`. Move with the arrow keys. Leave with `Ctrl + X`. If it asks
  to save and you didn't mean to change anything, press `N`.
- **Leave the lab** with `exit`. Come back in with `docker compose exec linkage bash`.
- **Only the `work` folder is kept.** It's a real folder on your computer (`linkage_lab/work`). Everything else in the
  lab is put back to new every time the lab starts, so you can't break anything.

## Part 1, guided

The story: a made-up town has 500 people on its staff, and 150 of them used a confidential support program. The town
wants to show what people came in for. So the plan is to take the names out and publish the rest. That table is the
**release**. It hasn't gone out yet, and you test it first.

Type each command in the lab, at the `lab@linkage:~$` prompt. Your numbers should be the same as the ones here.

### 1. Look at the two tables

Start Python:

```
python3
```

The prompt changes to `>>>`. Type these lines one at a time:

```python
import pandas as pd
release = pd.read_csv("release.csv", dtype={"zip": str})
release.head()
runners = pd.read_csv("runners.csv", dtype={"zip": str})
runners.head()
len(release), len(runners)
release.columns.intersection(runners.columns)
exit()
```

**What you should see:** the release has `record, age, zip, team, topic, sessions` and no names. The first record is 60
years old, ZIP code 51713, Parks, Burnout, 4 sessions. `runners.csv` is the public results page of the staff fun run, with
`name, age, zip, team, minutes`. The sizes are `(150, 200)`. The columns in both tables are `age`, `zip` and `team`.

![Python in the lab: the first five rows of both tables, the sizes 150 and 200, and the three shared columns](images/04-look.png)

**What it means:** you can sort the columns that matter into three kinds.

| Kind | What it is | Here |
|---|---|---|
| Identifier | Says who you are by itself | `name` |
| Quasi-identifier | Doesn't say much alone, but together they can point at one person | `age`, `zip`, `team` |
| Sensitive | What you don't want next to your name | `topic` |

You choose the quasi-identifiers yourself. Write your choice down, because everything you measure later only covers those
columns. We leave out `sessions`, and a coworker might know that one.

(`dtype={"zip": str}` reads the ZIP code as text. It's a label, and later you cut digits off it.)

### 2. Attack: join the tables

Read the program first (`Ctrl + X` to leave), then run it:

```
nano attack.py
```
```
python3 attack.py
```

**What you should see:** 150 records, 63 with a match, and **49** that are one record to one name. The last row is record 15,
a 52-year-old from Transit who came about sleep. The attack says that's Theo Birchmoor.

![The attack's output: 150 records, 63 with a match, 49 one record to one name, and five rows with names on them](images/05-attack.png)

**What it means:** the line that does the work is `release.merge(runners, on=SHARED)`. It keeps every pair of a record and
a runner with the same age, ZIP code and team. Then the program counts both ways: how many names fit a record, and how
many records fit a name. A pair only counts when both are 1.

### 3. The matches you can't use

```
python3 unclear.py
```

**What you should see:** 10 records fit more than one name. Record 4 could be Opal Dunmarrow or Quinn Vantry.

**What it means:** the data can't tell the attacker which one it is. All 150 records split like this:

| Records | |
|---|---|
| 49 | one record, one name |
| 10 | more than one name fits |
| 4 | one name fits, but that name fits another record too |
| 87 | nobody on the runner list fits |

(`unclear.py` also says 6 names have more than one record. That counts names. The 4 in this table counts records.)

### 4. Are the names right?

We made this data, so we have the answer key. A real attacker doesn't have that file.

```
python3 check.py
```

**What you should see:** 49 claims, **46 right and 3 wrong**. Record 54 is pinned on Emeka Yarrowgate, and it's really
Carmen Underbrook. Of the three real people, 0 are on the runner list.

![The unclear matches, then the check: 49 claims, 46 right, 3 wrong, with the three wrong names next to the real ones](images/06-check-claims.png)

**What it means:** Carmen didn't run. Somebody with the same age, ZIP code and team did, so the join put the wrong name on
her record. Being the only match in two tables doesn't mean you're the only one in town.

Was 3 out of 49 typical? This makes ten pairs of tables the same way and attacks each one:

```
python3 many_tables.py
```

**What you should see:** between 6 and 18 percent of the names are wrong. The pair you're using is seed 1, and it has the
fewest wrong names of all ten. So an attacker can't count on 46 out of 49.

![Ten pairs of tables attacked: 49 to 65 one-to-one matches each, and 6 to 18 percent of the names wrong](images/06-many-tables.png)

### 5. Measure k

Now switch sides. You're the town, and you want to know how exposed the release is.

All the records with the same age, ZIP code and team are one **group**. **k** is the size of the smallest group. With a k of
5, every record looks the same as at least 4 others in those columns.

```
python3 groups.py release.csv
```

**What you should see:** 150 records in 143 groups, k is **1**, and 136 records are alone in their group.

![The groups of the release: 150 records, 143 groups, the smallest group is 1, and 136 records are alone](images/07-groups.png)

**What it means:** almost every record is one of a kind. That's why the attack worked. (If your own data has empty cells:
`groupby` leaves those rows out unless you write `dropna=False`, so k can look better than it is.)

### 6. Say less, until k is 5

There are two tools. **Generalizing** means you say less: 50 to 59 in place of 52, or `5171*` in place of `51713`.
**Suppressing** means you leave something out, like a record that's still too rare. We want a k of 5. That's a common
choice, and still a choice.

```
nano coarser.py
```
```
python3 coarser.py
```

**What you should see:** five recipes. A recipe is how wide the age band is and how many ZIP digits you keep. The last
column says how many records are still in a group smaller than 5.

```
age band  ZIP digits  smallest group  records in groups under 5
       5           5               1         150 of 150 = 100%
      10           5               1         150 of 150 = 100%
      10           4               1           75 of 150 = 50%
      20           4               2           24 of 150 = 16%
      10           3               5             0 of 150 = 0%
```

Make a file from each of the last two recipes, and measure k on the finished files:

```
python3 publish.py 10 3 safer_a.csv
```
```
python3 groups.py safer_a.csv
```
```
python3 publish.py 20 4 safer_b.csv
```
```
python3 groups.py safer_b.csv
```

**What you should see:**

| | Release A | Release B |
|---|---|---|
| Age band, ZIP digits | 10 years, 3 digits | 20 years, 4 digits |
| Records left out | 0 | 24 |
| Records, groups | 150, 20 | 126, 16 |
| k | 5 | 5 |

![The five recipes, then release A and release B being made and measured: both have a smallest group of 5](images/08-publish.png)

**What it means:** both files pass. Always measure k on the exact file you'd hand out, and measure it again if you touch
the file. If you take one record out of a group of 5, it's a group of 4.

### 7. What did it cost?

```
python3 loss.py safer_a.csv 10 3
```
```
python3 loss.py safer_b.csv 20 4
```

**What you should see:**

| Loss | age | zip | team | mean |
|---|---|---|---|---|
| Release A | 0.18 | 1.00 | 0.00 | 0.39 |
| Release B | 0.48 | 0.52 | 0.16 | 0.39 |

**What it means:** 0 means the exact value is still there, and 1 means the column doesn't tell you anything anymore. For
every cell, the program asks how many exact values it could stand for. A record that was left out counts as 1. Every ZIP
code in this town starts with 517, so three digits say nothing. We never changed the team, so 0.16 is just the 24 people
who were dropped. The two files have the same score, to two decimals, and they lost very different things.

So also ask a real question. How many people under 35 came in about debt?

```
python3 query.py safer_a.csv
```
```
python3 query.py safer_b.csv
```

**What you should see:** in the original file it's 7. Release A says at least 5 and at most 10. Release B says at least 0 and
at most 9, and only for the records that are left.

![The loss scores of both releases, then the debt question answered from each one](images/09-loss.png)

**What it means:** for this question A is the better file. For a question about ZIP codes it's B. You want to know what the
data is for before you choose.

### 8. Attack it again

The attacker can see your bands, puts the runners in the same bands, and runs the same join:

```
python3 attack_again.py safer_a.csv 10 3
```
```
python3 attack_again.py safer_b.csv 20 4
```

**What you should see:** every name that matches points to at least 5 records, and one record to one name is **0** in both
files. It was 49.

### 9. What k doesn't see

k never looks at the sensitive column. So what if everybody in a group came in about the same thing?

```
python3 same_topic.py safer_a.csv
```
```
python3 same_topic.py safer_b.csv
```

**What you should see:** release A has 2 groups with only one topic, both Transit staff and both all Sleep. Release B has 0.

![The second attack finds no one-to-one matches, and the topic check finds two groups in release A where everybody has the topic Sleep](images/10-again.png)

Say you work with Theo Birchmoor, and you know he used the program. What does each file tell you?

```
python3 coworker.py safer_a.csv 10 3 "Theo Birchmoor"
```
```
python3 coworker.py safer_b.csv 20 4 "Theo Birchmoor"
```

**What you should see:** in A, 8 records could be his and all 8 say Sleep. In B, 14 records could be his, with five topics,
and 7 of them say Sleep.

![Theo's group in release A is 8 records, all Sleep. In release B it's 14 records with five topics](images/11-coworker.png)

**What it means:** in release A you don't know which record is Theo's, and you don't have to. This is a **homogeneity
attack**, and k-anonymity doesn't stop it. A rule called **l-diversity** was made for it: every group needs at least l
well-represented values in the sensitive column. We planted this leak. In the made-up town, the bus depot sent its staff
of 50 and over about sleep.

### 10. Why you publish only one of the two

A and B each have a k of 5. What if both of them get out? Somebody can put them side by side. A has the narrow age bands
and B has the longer ZIP code, and nothing stops you from lining up the rows: both files still have the **record number**,
and the **exact number of sessions**.

```
nano both.py
```
```
python3 both.py "Gita Zellwick"
```

**What you should see:**

```
records in both files: 126   k: 1   in groups under 5: 51
Gita Zellwick was in the program. Records that could be theirs:
  A only   6
  B only   5
  A and B  2
without the record number, records of B that fit just one of A: 86 of 126
```

![Release A and B side by side: k is 1, 51 records are in groups under 5, and 2 records could be Gita Zellwick's](images/12-both.png)

**What it means:** 126 records are in both files. Side by side, k falls from 5 to **1**, and 51 of those records are in a group
under 5. Take Gita Zellwick, one of the names from the first attack, and say you know she used the program. A alone leaves
6 records that could be hers, and B alone leaves 5. With both there are only **2**. So the best guess went from one in 5 to one in 2.

Taking the record number out doesn't fix it. The age band, the team, the topic and the exact number of sessions still
line up 86 of the 126 records with exactly one row in the other file.

So publish one, and keep the other to yourself. If you plan to give out a second version later, you have to test the two
together. And before you publish even one: take the record number out, because nobody outside needs it, and think about
whether the exact number of sessions has to be in there.

### What Part 1 does and doesn't prove

- It proves that on these tables, taking the names out wasn't enough, and that a k of 5 stopped the one-to-one matches on
  the three columns we counted.
- It doesn't tell you how exposed a real release is. The tables are made up.
- It doesn't cover columns you didn't count, a second release, or an attacker who knows more than you thought.

## Part 2, on your own

Another made-up town, with a harbor. About 900 people work there. Its walk-in clinic wants to publish a table about why
people came in, with the names taken out. And there is a public sign-up list for the harbor cleanup day.

This time there is no answer key in the lab. That's how it is for a real attacker too.

The files are in the `part2` folder:

| File | Rows | Columns |
|---|---|---|
| `clinic.csv` (what the clinic wants to publish) | 240 | `record, birth_year, neighborhood, job, reason, visits` |
| `cleanup.csv` (public) | 260 | `name, birthday, neighborhood, job, shift` |
| `places.csv` | 9 | `neighborhood, district`: which district each neighborhood is in |
| `jobs.csv` | 5 | `job, kind`: which kind of work each job is |

Like in Part 1, the data is made up, and there can be patterns in it that were put there on purpose.

**Your job:** put names on clinic records. Then make a version of the clinic table that is safer, and say what it cost.

The easiest way is to copy the programs from Part 1 into your `work` folder and change them there. In the lab:

```
cd ~
```
```
cp attack.py groups.py coarser.py publish.py loss.py query.py attack_again.py same_topic.py work/
```
```
cd work
```
```
ls
```

Open one with `nano`, for example `nano attack.py`. Save with `Ctrl + O` and then **Enter**, and leave with `Ctrl + X`. You can also
open the `linkage_lab/work` folder on your own computer and use any plain text editor (not Word).

![nano with a copy of attack.py from the work folder open. Box 1 is the list of shared columns, box 2 is the lines that load the tables](images/13-edit.png)

Box **1** is where you say which columns to join on. Box **2** is where the two tables are loaded. From the `work` folder, the
new files are at `../part2/clinic.csv` and `../part2/cleanup.csv`.

### Step A. Look, and choose your columns

1. Load both tables in `python3`, like in Part 1, and look at the first rows.
2. Sort every column of `clinic.csv` into identifier, quasi-identifier, sensitive, or something else.
3. Write down which quasi-identifiers you count, and why. For the numbers in the table below, count at least birth year,
   neighborhood and job.

### Step B. Attack

1. The two tables don't say the birth date the same way. Give the cleanup list a column that matches the clinic's.
2. Change your `attack.py` so it joins on your columns, and run it.
3. Save the one-to-one matches as `claims.csv` in your `work` folder, with at least the columns `record` and `name`.
4. Pick three of your claims. For each one, write one sentence: which record, which name, and what you'd now believe about
   that person.
5. You can't check them. Use what you saw in Part 1 to say how many could be wrong, and how a wrong one happens.

<details>
<summary>Hint: the birth year</summary>

A birthday such as `1985-08-02` is text here, and `.str[:4]` takes its first four characters. `.astype(int)` turns them into a
number, so they can match the numbers in the other table.

</details>

<details>
<summary>Hint: KeyError</summary>

A `KeyError` names a column your table doesn't have. Look for the old column names (`age`, `zip`, `team`, `topic`) in your copy.

</details>

### Step C. Measure k before

Change your `groups.py` and run it on `../part2/clinic.csv`. Write down k, the number of groups, and how many records are alone.

### Step D. Make it safer

The rule for your release:

- **k is at least 6**, on the columns you count.
- **At most 24 records are left out** (10 percent).

1. Change `coarser.py` so it can say less about each of your columns: years in bands, neighborhoods as districts, jobs as kinds
   of work. You can also take a whole column out. Set `K` at the top to 6, and change the text it prints to match.
2. Try at least four recipes. Write down the smallest group and how many records are still in a group under 6.
3. Choose two recipes that can pass the rule. Make a file from each one. Call the one you'd publish `safer.csv`. Keep the column
   names `birth_year`, `neighborhood`, `job` and `reason`. If you took a column out, put a `*` in every row of it.
4. Measure k again on the finished files.
5. Decide what to do with `record` and `visits`, and say why.

<details>
<summary>Hint: districts and kinds of work</summary>

`places.csv` can be made into a lookup, and `.map()` uses it to swap every value in a column:

```python
places = pd.read_csv("../part2/places.csv").set_index("neighborhood")["district"]
out["neighborhood"] = table["neighborhood"].map(places)
```

</details>

<details>
<summary>Hint: a recipe with three parts</summary>

In Part 1 a recipe was two numbers. Yours can have three parts: the years in a band, and how you show the place and the job. Every
program that calls `coarsen` has to pass all three.

</details>

<details>
<summary>Hint: the record number</summary>

`group_sizes`, `publish.py` and `loss.py` use the `record` column. If you don't want it in your release, take it out at the very end, and
keep a copy with it for your own measurements.

</details>

### Step E. Measure what you lost

For both of your files:

1. The score from `loss.py`, column by column, and the mean.
2. How many records you left out. And who were they? Look at whether one job or one age is hit more than the rest.
3. One real question: **how many patients born in 1985 or later came about anxiety?** Answer it from the original table, and
   then from each of your files. If a band has 1985 inside it, the answer is a range.
4. One more question of your own that somebody at the clinic would want to ask.

### Step F. Attack it again

1. Put the cleanup list in the same bands as your file, and run the join again. How many one-to-one matches are left?
2. Is there a group where every record has the same reason? If there is, say what that gives away and what you'd do about it.
3. Are both of your files safe to publish together? Test it or explain it.

### Step G. Check your files

This is typed on your own computer, so type `exit` first:

```
docker compose exec linkage check files
```

It says whether `work/claims.csv` and `work/safer.csv` load and have the right columns. It doesn't say whether your answers are
right.

### Your results

Copy this table and fill it in.

| | Original | Recipe 1: | Recipe 2: |
|---|---|---|---|
| Columns you counted | | | |
| What you did to birth year | nothing | | |
| What you did to neighborhood | nothing | | |
| What you did to job | nothing | | |
| k | | | |
| Groups | | | |
| Records alone in their group | | | |
| Records left out | 0 | | |
| Loss: birth year | 0 | | |
| Loss: neighborhood | 0 | | |
| Loss: job | 0 | | |
| Loss: mean | 0 | | |
| Born in 1985 or later, came about anxiety | | | |
| Your own question: | | | |
| One-to-one matches | | | |
| Groups with only one reason | | | |

And the recipes you tried:

| Birth year | Neighborhood | Job | Smallest group | Records in groups under 6 |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |

### What your result does and doesn't prove

- It shows how many clinic records get one name on these two tables. It doesn't show that the names are right. You'd need an
  answer key or somebody to ask, and you have neither.
- k is only about the columns you counted. Somebody who knows how often a person went to the clinic, or who has your other file,
  can still get further.
- The loss score depends on how you count. A low score doesn't mean your release is useful, and a high one doesn't mean it's
  useless. That's what the real questions are for.
- The town is made up, so the numbers say nothing about a real clinic.

## What to hand in

1. **A diagram** of the attack: the two tables, the columns they share, and what the joined table tells the attacker. Drawn by
   hand is fine.
2. **The two tables** above, filled in.
3. **Your files:** `claims.csv`, `safer.csv` and your changed programs, all from `linkage_lab/work`.
4. **Short answers**, a few sentences each:
   - Which columns did you count, and which ones did you leave out? What could go wrong with the ones you left out?
   - How many of your claims could be wrong, and why?
   - Which of your two files would you publish, and for what use? What did it cost, and who got left out?
   - What does your file still give away?
   - Why don't you publish both?

Your instructor tells you where and how to hand it in. If you do this on your own, keep it as your write-up.

## Stop the lab, and come back later

If you're still in the lab, type `exit`. Then, in the lab's folder:

```
docker compose down
```

**It worked if** the line for `linkage-lab-linkage-1` ends in `Removed`. Your `work` folder stays. The files you made outside it
(such as `safer_a.csv` in Part 1) are gone, and the commands of Part 1 make them again. On Windows and Mac you can then quit
Docker Desktop.

To come back another day:

1. Windows and Mac: open Docker Desktop and wait for **Engine running**.
2. Open a terminal and run `cd ~/HumanBehaviorsPrivacy_Labs-main/linkage_lab`
3. Run `docker compose up -d --wait`. This time it takes seconds, not minutes.
4. Run `docker compose exec linkage bash`, and `cd work` for Part 2.

## Troubleshooting

| What you see | What to do |
|---|---|
| `docker` is not recognized, or `command not found` | Docker isn't installed, or this terminal was open before you installed it. Close the terminal, open a new one, try again. Still there? Redo step 1 |
| `Cannot connect to the Docker daemon`, or an error with `dockerDesktopLinuxEngine` | Docker isn't running. Windows and Mac: open Docker Desktop and wait for **Engine running**. Linux: `sudo systemctl start docker` |
| `permission denied` with `docker.sock` (Linux) | You haven't restarted since `usermod` in step 1. Restart the computer |
| Docker Desktop says virtualization is not enabled (Windows) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| `no configuration file provided: not found` | You're in the wrong folder, or you're still inside the lab. Type `exit` if the line starts with `lab@linkage`, then run `cd ~/HumanBehaviorsPrivacy_Labs-main/linkage_lab` |
| `docker: command not found` and the line starts with `lab@linkage` | You're inside the lab. Commands that start with `docker` are typed on your own computer: type `exit` first |
| `service "linkage" is not running` | Run step 4 again |
| `Version '...' for '...' was not found` while it builds | Debian changed a package in a way the lab didn't expect. Download the lab again (step 3) in case it was fixed |
| `no space left on device` | Free up disk space, then run step 4 again |
| A download fails or times out | Check your internet, turn off a VPN if you use one, and run step 4 again |
| The check says `FAIL` for the work folder, or `Permission denied` when you save (Linux) | On your own computer, in the `linkage_lab` folder, run `chmod a+rwx work` |
| `FileNotFoundError` with `safer_a.csv`, `safer_b.csv` or `claims.csv` | The lab was restarted, or a step was skipped. In Part 1, run `attack.py` and the two `publish.py` commands again |
| `FileNotFoundError` in Part 2 | From the `work` folder the tables are at `../part2/clinic.csv`. Run `pwd`: it should say `/home/lab/work` |
| The line starts with `>>>` and commands don't work | You're still in Python. Type `exit()` |
| You broke a program in Part 1 | `exit`, then `docker compose restart`. Everything outside `work` is new again |
| You broke a program in Part 2 | Copy it again: `cp ~/attack.py ~/work/` (this replaces your copy) |

Still stuck? Copy the last command you typed and everything it printed, and send that along with your question. If the lab
doesn't start, add what `docker compose logs` prints. (When the lab is fine, it prints nothing.)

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
| `setup/Dockerfile` | How the lab's image is built: Debian, Python, pandas and nano |
| `setup/start.sh` | Puts the programs and the tables in the home folder at every start |
| `setup/lab_check.py` | The checks of step 5, and `check files` for Part 2 |
| `setup/nanorc` | Settings of the text editor |
| `programs/make_data.py` | Makes the tables of Part 1. The same seed always gives the same tables |
| `programs/attack.py`, `unclear.py`, `check.py`, `many_tables.py` | The attack, the unclear matches, the answer key, and ten more pairs of tables |
| `programs/groups.py`, `coarser.py`, `publish.py` | Measure k, try recipes, and make a safer file |
| `programs/loss.py`, `query.py` | What it cost: the score, and the debt question |
| `programs/attack_again.py`, `same_topic.py`, `coworker.py`, `both.py` | The attack on the safer files, and what k doesn't see |
| `part2/` | The tables of Part 2 |
| `work/` | Your own files. The only folder that is kept |
| `images/` | The pictures in this guide |
