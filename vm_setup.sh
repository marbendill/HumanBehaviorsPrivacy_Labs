#!/usr/bin/env bash
# Gets a fresh Debian or Ubuntu virtual machine ready for the labs in this repository.
#
#   bash vm_setup.sh                 install Docker and curl, then check everything
#   bash vm_setup.sh --wireshark     the same, plus Wireshark (the network lab uses it)
#   bash vm_setup.sh --check         only check, install nothing
#
# Run it as your normal user, not as root. It asks for your password once (sudo).
# It is safe to run again: what is already there stays as it is.
# Guide: VM_SETUP.md. Docker's own steps, which this follows: https://docs.docker.com/engine/install/debian/

set -euo pipefail

want_wireshark=no
only_check=no
for arg in "$@"; do
  case "$arg" in
    --wireshark) want_wireshark=yes ;;
    --check) only_check=yes ;;
    -h|--help) sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown option: $arg (use --wireshark, --check or --help)" >&2; exit 2 ;;
  esac
done

stop() { echo; echo "STOPPED  $1" >&2; exit 1; }
step() { echo; echo "== $1"; }

# --- Is this a system the script knows? ---------------------------------------------------------
[ "$(uname -s)" = Linux ] || stop "This script runs inside the Linux virtual machine, not on Windows or a Mac."
[ "$(id -u)" -ne 0 ] || stop "Run it as your normal user, without sudo in front: bash vm_setup.sh"
# shellcheck disable=SC1091
. /etc/os-release
case "${ID:-}" in
  debian|ubuntu) ;;
  *) stop "This script knows Debian and Ubuntu. This system is ${PRETTY_NAME:-unknown}." ;;
esac
case "$(dpkg --print-architecture)" in
  amd64|arm64) ;;
  *) stop "The labs need a 64-bit system (amd64 or arm64)." ;;
esac
command -v sudo >/dev/null || stop "sudo is missing. See Troubleshooting in VM_SETUP.md, 'is not in the sudoers file'."
me="$(id -un)"

# --- Install ------------------------------------------------------------------------------------
if [ "$only_check" = no ]; then
  step "Your password, please (nothing shows while you type)"
  sudo -v || stop "sudo did not accept you. See Troubleshooting in VM_SETUP.md."

  apt_install() { sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -q "$@"; }

  # Docker's guide says these packages from the Linux maker get in the way of Docker's own.
  # A fresh VM has none of them. If one is there, stop and ask instead of removing it.
  in_the_way="$(dpkg-query -W -f='${db:Status-Abbrev} ${Package}\n' \
      docker.io docker-compose docker-doc docker-buildx podman-docker containerd runc 2>/dev/null \
      | awk '$1 == "ii" {print $2}' | xargs || true)"
  [ -z "$in_the_way" ] || stop "Remove these packages first, then run this script again: sudo apt-get remove $in_the_way"

  step "curl and the list of packages"
  sudo apt-get update -q
  apt_install ca-certificates curl

  step "Docker, from Docker's own package server"
  sudo install -m 0755 -d /etc/apt/keyrings
  sudo curl -fsSL "https://download.docker.com/linux/$ID/gpg" -o /etc/apt/keyrings/docker.asc
  sudo chmod a+r /etc/apt/keyrings/docker.asc
  sudo tee /etc/apt/sources.list.d/docker.sources >/dev/null <<EOF
Types: deb
URIs: https://download.docker.com/linux/$ID
Suites: ${UBUNTU_CODENAME:-$VERSION_CODENAME}
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
  sudo apt-get update -q
  apt_install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
  sudo systemctl enable --now docker

  # Lets you use docker without sudo. It also gives your user full control of this machine through
  # Docker, which is fine in a practice VM. It counts after a restart.
  sudo usermod -aG docker "$me"

  if [ "$want_wireshark" = yes ]; then
    step "Wireshark"
    # "true" lets the members of the group wireshark capture without being root.
    echo "wireshark-common wireshark-common/install-setuid boolean true" | sudo debconf-set-selections
    apt_install wireshark
    # Also for the case that Wireshark was already there with the answer "no".
    sudo DEBIAN_FRONTEND=noninteractive dpkg-reconfigure wireshark-common
    sudo usermod -aG wireshark "$me"
  fi
fi

# --- Check --------------------------------------------------------------------------------------
fails=0
pass() { echo "PASS  $1"; }
fail() { echo "FAIL  $1"; fails=$((fails + 1)); }
in_group() { [[ " $(id -nG "$me") " == *" $1 "* ]]; }      # what the system has on file
active_group() { [[ " $(id -nG) " == *" $1 "* ]]; }        # what counts in this session

step "Check"
pass "$PRETTY_NAME, $(dpkg --print-architecture)"

mem_mb=$(awk '/^MemTotal/ {print int($2 / 1024)}' /proc/meminfo)
if [ "$mem_mb" -ge 3500 ]; then pass "memory: $mem_mb MB"
else fail "memory: $mem_mb MB. Shut the VM down and give it at least 4096 MB"; fi

if command -v docker >/dev/null; then docker_there=yes; need_gb=12; else docker_there=no; need_gb=15; fi
disk_gb=$(df --output=avail -BG / | tail -1 | tr -dc '0-9')
if [ "$disk_gb" -ge "$need_gb" ]; then pass "free disk space: $disk_gb GB"
else fail "free disk space: $disk_gb GB. The labs need $need_gb GB. Remove a lab you are done with"; fi

if command -v curl >/dev/null; then pass "curl is installed"; else fail "curl is not installed"; fi

if [ "$docker_there" = yes ]; then
  # Before the restart your user can't reach Docker yet, so the script asks through sudo.
  if active_group docker; then dock() { docker "$@"; }; else dock() { sudo docker "$@"; }; fi

  engine=$(dock version --format '{{.Server.Version}}' 2>/dev/null || true)
  if [ -n "$engine" ] && [ "${engine%%.*}" -ge 25 ]; then pass "Docker Engine $engine is running"
  else fail "Docker Engine is not running, or is older than 25 (found: ${engine:-nothing})"; fi

  compose=$(dock compose version --short 2>/dev/null || true)
  if [ -n "$compose" ]; then pass "Docker Compose $compose"; else fail "Docker Compose is missing"; fi

  if systemctl is-enabled --quiet docker; then pass "Docker starts by itself with the VM"
  else fail "Docker does not start by itself"; fi

  had_hello=$(dock image ls -q hello-world 2>/dev/null || true)
  hello=$(dock run --rm hello-world 2>/dev/null || true)
  if [[ "$hello" == *"Hello from Docker"* ]]; then pass "Docker can download and run a container"
  else fail "Docker could not run its test container. Check the VM's internet connection"; fi
  [ -n "$had_hello" ] || dock image rm hello-world >/dev/null 2>&1 || true

  if in_group docker; then pass "$me may use docker without sudo"; else fail "$me is not in the group docker"; fi
else
  fail "Docker is not installed"
fi

if [ "$want_wireshark" = yes ] || command -v wireshark >/dev/null; then
  if command -v wireshark >/dev/null; then pass "Wireshark $(dpkg-query -W -f='${Version}' wireshark) is installed"
  else fail "Wireshark is not installed"; fi
  if in_group wireshark && [ "$(stat -c %G /usr/bin/dumpcap 2>/dev/null)" = wireshark ]; then
    pass "$me may capture without being root"
  else fail "$me may not capture yet. Run: bash vm_setup.sh --wireshark"; fi
fi

echo
if [ "$fails" -gt 0 ]; then
  echo "$fails check(s) failed. Look the line up under Troubleshooting in VM_SETUP.md."
  exit 1
fi
echo "all checks passed"
restart=no
if ! active_group docker; then restart=yes; fi
if command -v wireshark >/dev/null && in_group wireshark && ! active_group wireshark; then restart=yes; fi
if [ "$restart" = yes ]; then
  echo "NEXT: restart the VM with this command:  sudo reboot"
  echo "What this script allowed your user to do only counts after that."
else
  echo "Ready. Open a lab's README.md and go on from there."
fi
