# Run the labs in a virtual machine

Can't install Docker on your computer, or don't want to? Then use this guide. You make a **virtual machine** (VM): a
second computer that lives in a window on your own. You put Linux on it, run one script, and do the lab in there.

**Time:** about 1 to 2 hours the first time, mostly waiting. You only do it once, for all the labs.

You don't need to know Linux or the command line. Do the steps in order. Every step says what you should see when it
worked. If you see something else, go to [Troubleshooting](#troubleshooting) before you go on.

> Docker already works on your computer? Then you don't need this guide. Go to the lab's own `README.md`.

**What we tried ourselves:** installing Debian, the setup script and the tracker lab (steps 4, 5, 6 and 8), on a Mac with
an Apple chip, in Parallels Desktop, with Debian 13.8 for ARM, on 2026-12-25. We copied the labs into the VM instead of
downloading them there with the `wget` line in step 6. We did not try VirtualBox or UTM, their snapshots, or the x64
version of Debian. Those steps come from the makers' own guides, read the same day and linked at the
end. A button may have a slightly different name on your screen.

## Contents

- [What you need](#what-you-need)
- [Step 1. Install the VM app](#step-1-install-the-vm-app): [Windows](#windows), [Mac with an Intel chip](#mac-with-an-intel-chip),
  [Mac with an Apple chip](#mac-with-an-apple-chip), [Linux](#linux)
- [Step 2. Download Debian Linux and check it](#step-2-download-debian-linux-and-check-it)
- [Step 3. Make the virtual machine](#step-3-make-the-virtual-machine): [VirtualBox](#in-virtualbox), [UTM](#in-utm)
- [Step 4. Install Debian](#step-4-install-debian)
- [Step 5. Start it for the first time](#step-5-start-it-for-the-first-time)
- [Step 6. Run the setup script](#step-6-run-the-setup-script)
- [Step 7. Take a snapshot](#step-7-take-a-snapshot)
- [Step 8. Open a lab](#step-8-open-a-lab)
- [Stop, and come back later](#stop-and-come-back-later)
- [Troubleshooting](#troubleshooting)
- [Removing everything](#removing-everything)
- [Where these steps come from](#where-these-steps-come-from)

## What you need

- A computer with 8 GB of memory or more. 16 GB is more comfortable.
- 30 GB of free disk space. The VM may grow to 40 GB if you keep several labs in it.
- Internet, for about 2 GB of downloads plus what the lab itself downloads.
- An account that is allowed to install software on the computer.

Everything here is free for personal and classroom use.

| Your computer | VM app | Debian version |
|---|---|---|
| Windows, x64 processor | VirtualBox | `amd64` |
| Windows, ARM processor | VirtualBox (Oracle calls this one experimental) | `arm64` |
| Mac with an Intel chip | VirtualBox | `amd64` |
| Mac with an Apple chip | UTM | `arm64` |
| Linux, x64 processor | VirtualBox | `amd64` |

`amd64` is the normal name for x64, also when the processor is from Intel.

**Which one do I have?**

- **Windows:** click **Start**, type `About your PC`, press **Enter** and read the line **System type**. It says
  **x64-based processor** (most computers) or **ARM-based processor**.
- **Mac:** click the **Apple menu** (top left), then **About This Mac**. It says **Chip: Apple M...** or
  **Processor: Intel**.
- **Linux:** open a terminal and run `uname -m`. `x86_64` is x64.

## Step 1. Install the VM app

### Windows

You need Windows 10 or 11 on x64, or Windows 11 on ARM.

1. Open <https://www.virtualbox.org/wiki/Downloads> and click **Windows hosts**. It is one download for both processors.
   You don't need the Extension Pack.
2. Open your **Downloads** folder and double-click the file that starts with **VirtualBox**. When Windows asks if the app
   may make changes, click **Yes**.
3. Keep the settings it suggests and click through to the end.

**It worked if** VirtualBox opens and shows a **New** button.

> **ARM:** Oracle lists Windows 11 on ARM as an experimental feature. If the VM doesn't start there, use Docker Desktop
> (see the lab's `README.md`) or another computer.

### Mac with an Intel chip

You need macOS 13 or newer.

1. Open <https://www.virtualbox.org/wiki/Downloads> and click **macOS / Intel hosts**.
2. Open your **Downloads** folder and double-click the file that starts with **VirtualBox** and ends in `.dmg`.
3. In the window that opens, double-click **VirtualBox.pkg** and follow the installer. Type your Mac password if it asks.

**It worked if** VirtualBox is in your **Applications** folder, opens, and shows a **New** button.

### Mac with an Apple chip

You need macOS 12 or newer.

1. Open <https://mac.getutm.app/> and click **Download for Mac**. That one is free. The version in the Mac App Store is
   the same app, but costs money and pays for the work on it.
2. Open your **Downloads** folder, double-click **UTM.dmg**, and drag **UTM** onto the **Applications** folder.
3. Open **Applications** and double-click **UTM**. If your Mac asks whether to open it, click **Open**.

**It worked if** UTM opens and has a **+** button.

### Linux

On Linux you can also install Docker directly, which is less work: see the lab's `README.md`. If you still want a VM:

1. Open <https://www.virtualbox.org/wiki/Linux_Downloads> and click the name and version of your Linux.
2. Install the file you downloaded. On Ubuntu or Debian, open a terminal and run:

   ```
   sudo apt-get install ~/Downloads/virtualbox-*.deb
   ```

**It worked if** you find **VirtualBox** in your apps, it opens, and it shows a **New** button.

These packages are for x64 only. On an ARM computer with Linux, install Docker directly.

## Step 2. Download Debian Linux and check it

Debian is a free Linux, made by volunteers all over the world. You download one file that ends in `.iso`. It works like an
install disc.

1. Open the page for your version (see the table in [What you need](#what-you-need)):
   - `amd64`: <https://cdimage.debian.org/debian-cd/current/amd64/iso-cd/>
   - `arm64`: <https://cdimage.debian.org/debian-cd/current/arm64/iso-cd/>
2. Scroll down to the list of files. Click the one named `debian-`, a version number, your version, `-netinst.iso`. For
   example `debian-13.8.0-amd64-netinst.iso`. Not the ones with `edu` or `mac` in the name. It is about 800 MB.
3. On the same page, click **SHA256SUMS** and leave that page open. It has one long code for every file.
4. Now let your computer work out the code of the file you got. Open a terminal and run the line for your computer:

   **Windows** (click **Start**, type `PowerShell`, press **Enter**):

   ```
   Get-FileHash "$HOME\Downloads\debian-*-netinst.iso" | Format-List
   ```

   **Mac** (press `Cmd + Space`, type `Terminal`, press **Enter**):

   ```
   shasum -a 256 ~/Downloads/debian-*-netinst.iso
   ```

   **Linux** (press `Ctrl + Alt + T`):

   ```
   sha256sum ~/Downloads/debian-*-netinst.iso
   ```

**It worked if** the code is the same as the one next to your file's name on the **SHA256SUMS** page. Compare the first
eight and the last eight characters. Capital letters or small ones make no difference.

**Not the same?** Then the download broke, or it isn't the file Debian made. Delete it and download it again. Don't
install it.

## Step 3. Make the virtual machine

Use these settings. They are enough for every lab here.

| Setting | Value | Why |
|---|---|---|
| Name | `labs` | Any name works |
| Memory | `4096` MB. If your computer has 16 GB or more: `8192` MB | Less than half of what your computer has |
| Processors | `2`. If your computer has 8 or more: `4` | Not more than half of what your computer has |
| Disk | `40` GB | It starts small and grows while you use it |

### In VirtualBox

1. Open VirtualBox and click **New**.
2. **Name:** type `labs`.
3. **ISO Image:** choose the Debian file from step 2. VirtualBox fills in Linux and Debian by itself. If it doesn't, choose
   **Linux** and **Debian (64-bit)**.
4. **Turn unattended installation off**, so you see the same screens as in this guide. On ARM there is no such option.
5. **Memory, processors, disk size:** use the values from the table.
6. Finish the wizard. `labs` is now in the list on the left.
7. Select `labs` and click **Start**. A window opens with a menu.

### In UTM

1. Open UTM and click the **+** button.
2. Choose **Virtualize**, then **Linux**.
3. Set the memory and the processors (**CPU Cores**) from the table, and click **Continue**.
4. Click **Browse** and choose the Debian file from step 2. Leave **Use Apple Virtualization** off, if you see it. Click
   **Continue**.
5. Set the disk size from the table, and click **Continue**.
6. Skip the shared folder with **Continue**. Type `labs` as the name and click **Save**.
7. Select `labs` and click the **Run** button (the triangle). A window opens with a menu.

**It worked if** you see the menu in the first picture of step 4.

> **Is your mouse stuck in the window?** In VirtualBox, press the **Ctrl** key on the **right** side of the keyboard. On an
> Intel Mac, press the **left Command** key.

## Step 4. Install Debian

The installer asks one question per screen. This only touches the VM's own disk, not your computer's.

1. In the menu, use the arrow keys to select **Graphical install** and press **Enter**. On `amd64` it is the first line
   and already selected.

   ![The Debian installer's menu. A box marks the line Graphical install.](vm_images/01-installer-menu.png)

2. **Language, location, keyboard:** choose yours and click **Continue** each time. We used **English**, **United States**
   and **American English**.
3. **Hostname:** type `labs`. **Domain name:** leave it as it is.
4. **Root password: leave both fields empty** and click **Continue**. This one matters. With empty fields, your own user
   may install software, and the setup script needs that.

   ![The screen Set up users and passwords. A box marks the two root password fields, both empty.](vm_images/02-root-password-empty.png)

5. **Full name:** type `Student`. **Username:** keep `student`. These don't have to be your real name.
6. **Password:** make one up, type it twice, and **write it down**. You need it to log in and to run the script. Don't use
   a password you use somewhere else.
7. **Time zone:** choose yours.
8. **Partition disks:** keep what is selected and click **Continue** on four screens: **Guided - use entire disk**, the one
   disk in the list, **All files in one partition**, and **Finish partitioning and write changes to disk**.
9. **Write the changes to disks?** Select **Yes** and click **Continue**. "Disk" here is the VM's own 40 GB disk.

   ![The question Write the changes to disks. A box marks the answer Yes, which is selected.](vm_images/03-write-changes.png)

10. Wait a few minutes. **Scan extra installation media?** Keep **No**.
11. **Mirror country, mirror, proxy:** keep what is there and click **Continue** three times. The proxy stays empty.
12. **Participate in the package usage survey?** Keep **No**.
13. **Software selection:** set the check marks like this. **Debian desktop environment** on, **GNOME** off, **Xfce** on,
    **standard system utilities** on, everything else off. On `amd64`, GNOME is on when you get here, so click it off.
    Xfce is a small, fast desktop.

    ![The software list. Boxes mark the three lines that are on: Debian desktop environment, Xfce and standard system utilities.](vm_images/04-software-selection.png)

14. Click **Continue** and wait. This downloads the desktop. It took us 3 minutes on a fast connection. Expect 10 to 30.
15. If it asks to **install the GRUB boot loader** to your primary drive, select **Yes**, then the line with `/dev/sda`.
    It doesn't ask this on every computer.
16. **Installation complete:**
    - **VirtualBox:** click **Continue**. The VM starts again by itself.
    - **UTM:** click **Continue**. If the screen stays black, that's a known problem: stop the VM with the power button in
      its window. In UTM's main window, select `labs`, find **CD/DVD** at the bottom right, open its menu and choose
      **Clear**. Then click **Run** again.

**It worked if** the VM starts and shows a login window, not the installer's menu.

## Step 5. Start it for the first time

1. Type `student` in the first field and your password in the second, and click **Log In**.

   ![The login window with an empty field for the user name and one for the password.](vm_images/05-first-login.png)

2. You see the desktop. Click the **terminal** icon at the bottom, the black one. Or press `Ctrl + Alt + T`.

   ![The Xfce desktop with an open terminal. A box marks the terminal icon in the bar at the bottom.](vm_images/06-desktop-terminal.png)

A **terminal** is a window where you type commands. You type (or paste) one line, press **Enter**, and wait until the
line that ends in `$` comes back before the next one.

3. **Screen too small?** Click **Applications** (top left), **Settings**, **Display**, choose a bigger **Resolution** and
   click **Apply**.
4. **Open this guide inside the VM**, so you can copy the commands from it. Click the **globe** at the bottom to open
   Firefox and go to `github.com/marbendill/HumanBehaviorsPrivacy_Labs`. Then click `VM_SETUP.md`. Copy in Firefox with
   `Ctrl + C`, and paste in the terminal with `Ctrl + Shift + V`.

**It worked if** you have a terminal with a line that ends in `$`, and this page open in Firefox.

## Step 6. Run the setup script

The script installs Docker from Docker's own server, and `curl`. Then it checks everything. You can read it first: it is
[`vm_setup.sh`](vm_setup.sh).

1. In the VM's terminal, run these one at a time. They download the labs and unpack them:

   ```
   cd ~
   ```
   ```
   wget -O labs.tar.gz https://github.com/marbendill/HumanBehaviorsPrivacy_Labs/archive/refs/heads/main.tar.gz
   ```
   ```
   tar -xf labs.tar.gz
   ```

2. Run the script. **For the network lab**, use the second line instead. It also installs Wireshark.

   ```
   bash ~/HumanBehaviorsPrivacy_Labs-main/vm_setup.sh
   ```
   ```
   bash ~/HumanBehaviorsPrivacy_Labs-main/vm_setup.sh --wireshark
   ```

3. When it asks for your password, type the one from step 4 and press **Enter**. Nothing shows while you type. That's
   normal.
4. Wait until the `$` comes back. It prints a lot of text. This takes 1 to 10 minutes, depending on your internet.

**It worked if** the end looks like this, with your own numbers and no `FAIL`:

```
== Check
PASS  Debian GNU/Linux 13 (trixie), arm64
PASS  memory: 3912 MB
PASS  free disk space: 30 GB
PASS  curl is installed
PASS  Docker Engine 29.10.2 is running
PASS  Docker Compose 5.8.1
PASS  Docker starts by itself with the VM
PASS  Docker can download and run a container
PASS  student may use docker without sudo

all checks passed
NEXT: restart the VM with this command:  sudo reboot
What this script allowed your user to do only counts after that.
```

With `--wireshark` there are two more lines, as in this picture:

![The end of the script in the terminal: eleven PASS lines, all checks passed, and the line that says to restart.](vm_images/07-setup-check-passed.png)

5. Restart the VM, and log in again:

   ```
   sudo reboot
   ```

You can run the script again at any time. What is already there stays as it is. To only check, and install nothing, add
`--check` at the end instead.

> The script lets your user run Docker without `sudo`. That also gives your user full control of the VM. In a practice VM
> that's fine. Think twice before you do it on a computer you use for other things.

## Step 7. Take a snapshot

A snapshot saves the VM as it is now. If something breaks later, you go back to it in a minute.

1. Shut the VM down: click **Applications**, **Log Out**, then **Shut Down**.
2. **VirtualBox:** select `labs`, open **Snapshots**, click **Take**, and name it `ready for labs`.
   **UTM:** select `labs`, open the **Snapshots** tab under the picture of the screen, click **New**, and name it
   `ready for labs`. You need UTM 5 or newer for this.
3. Start the VM again.

**To go back:** shut the VM down, select the snapshot and click **Restore**. Everything you did in the VM after the
snapshot is gone then, so copy your notes out first.

## Step 8. Open a lab

From here on, the VM is a normal Linux computer with Docker. Follow the lab's own `README.md`, **inside the VM**. Skip
its steps for installing Docker and downloading the lab: you did both. This is how it goes for the
[tracker lab](tracker_lab/README.md):

1. Log in, open a terminal, and go to the lab's folder:

   ```
   cd ~/HumanBehaviorsPrivacy_Labs-main/tracker_lab
   ```

2. Start the lab. The first time, it downloads and builds. That took us a minute and a half; expect 5 to 20.

   ```
   docker compose up -d --build --wait
   ```

3. Check it:

   ```
   docker compose exec browser check
   ```

   **It worked if** the last line is `all checks passed`.

   ![The lab's check in the VM's terminal: ten PASS lines and all checks passed.](vm_images/08-lab-check-passed.png)

4. Open **Firefox in the VM** (the globe) and go to `http://localhost:6080`. Use the VM's Firefox, not the browser on your
   own computer: `localhost` means "this computer", and the lab runs in the VM.

   ![The tracker lab open in Firefox in the VM: the practice sites on the left, the evidence panel on the right.](vm_images/09-lab-open-in-the-vm.png)

5. Do the exercises in the lab's `README.md`.

**A lab that isn't in your folder yet?** Labs get added. Download them again with the three commands from
[step 6](#step-6-run-the-setup-script), number 1. That writes the new files over the old ones, so first copy anything you
changed in there.

## Stop, and come back later

1. Stop the lab. In its folder, run `docker compose down`.
2. Shut the VM down: **Applications**, **Log Out**, **Shut Down**.

To come back: open VirtualBox or UTM, start `labs`, log in, open a terminal, go to the lab's folder, and run
`docker compose up -d --wait`. This time it takes seconds, not minutes.

## Troubleshooting

### The VM app and the installer

| What you see | What to do |
|---|---|
| An error about **VT-x**, **AMD-V** or virtualization (Windows, Linux) | It has to be turned on in the computer's BIOS/UEFI settings. Search the web for your computer's model and "enable virtualization" |
| The VM is very slow on Windows, with a green turtle at the bottom of its window | Windows' own Hyper-V is running, and Oracle says the two get in each other's way. You can go on, it's just slower. To turn Hyper-V off, follow [Oracle's page](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Troubleshooting.html). Docker Desktop and WSL need Hyper-V's parts, so don't do that if you use them |
| The VM doesn't find anything to start, or says no bootable device | Often the wrong Debian version for your processor. Check the table in [What you need](#what-you-need). If it's right, check that the VM's CD/DVD drive has the Debian file |
| After the install, the installer's menu comes back | The install disc is still in. Shut the VM down. VirtualBox: **Settings**, **Storage**, click the Debian file, and remove it from the drive. UTM: **CD/DVD**, **Clear**. Start the VM again |
| Your mouse is stuck in the VM's window | VirtualBox: press the **right Ctrl** key. On an Intel Mac: the **left Command** key |
| The installer can't find a mirror, or a download fails | Check your internet and turn off a VPN if you use one. Then go back one screen and try again |

### In Linux

| What you see | What to do |
|---|---|
| `student is not in the sudoers file` | You typed a root password in step 4. Run `su -`, type that root password, run `/usr/sbin/usermod -aG sudo student`, then `/usr/sbin/reboot`. Then do step 6 again |
| `sudo` says `Sorry, try again` | It's the password from step 4, number 6. Check **Caps Lock** |
| `Could not get lock` | Linux is updating itself. Wait five minutes and run the script again |
| `Could not resolve`, or `Temporary failure in name resolution` | The VM has no internet. Check that your own computer has it, then restart the VM |
| `FAIL  memory` | Shut the VM down, give it 4096 MB or more in its settings, start it, and run the script again |
| `FAIL  free disk space` | Remove a lab you're done with (see its `README.md`, "Removing everything"), then run `docker builder prune --all` |
| `FAIL  Docker could not run its test container` | Check the VM's internet and run the script again |
| `STOPPED  Remove these packages first` | This Linux has another Docker. Run the command the script shows, if you don't need that one. Then run the script again |
| `permission denied` with `docker.sock` | You haven't restarted since the script. Run `sudo reboot` |
| `http://localhost:6080` doesn't open | Use Firefox inside the VM. Still nothing? See Troubleshooting in the lab's `README.md` |

Still stuck? Run `bash ~/HumanBehaviorsPrivacy_Labs-main/vm_setup.sh --check`, and send what it prints along with your
question.

## Removing everything

Everything the labs made is inside the VM, so you remove it all at once:

1. Copy out what you want to keep, such as your notes and screenshots.
2. Shut the VM down.
3. **VirtualBox:** right-click `labs`, choose **Remove**, and then the choice that also deletes its files.
   **UTM:** right-click `labs` and choose **Delete**.
4. Delete the Debian `.iso` file from your **Downloads** folder.
5. Remove the VM app, if you don't need it anymore:
   - **VirtualBox on Windows:** uninstall it in **Settings**, **Apps**, like any other app.
   - **VirtualBox on a Mac:** open the `.dmg` file again and double-click the uninstall icon.
   - **VirtualBox on Ubuntu or Debian:** `sudo apt-get remove "virtualbox-*"`
   - **UTM:** drag it from **Applications** to the Trash.

## Where these steps come from

All read on 2026-12-25. If a screen looks different from this guide, the maker's page is right.

| What | Maker's page |
|---|---|
| VirtualBox | [Download](https://www.virtualbox.org/wiki/Downloads), [installing](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html), [making a VM](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/create-vm.html), [snapshots and removing](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html) |
| UTM | [Download](https://mac.getutm.app/), [installing](https://docs.getutm.app/installation/macos/), [making a Linux VM](https://docs.getutm.app/guides/ubuntu/), [snapshots](https://docs.getutm.app/advanced/snapshots/) |
| Debian | [Download](https://www.debian.org/distrib/netinst), [checking the download](https://www.debian.org/CD/verify), [install guide](https://www.debian.org/releases/stable/installmanual) |
| Docker | [Installing on Debian](https://docs.docker.com/engine/install/debian/), [using it without sudo](https://docs.docker.com/engine/install/linux-postinstall/) |
