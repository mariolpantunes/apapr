#!/usr/bin/env bash
# winpc.sh: RDP into a Windows PC, install key-only OpenSSH on it, write ~/.ssh/config.
# Usage: winpc.sh {setup|rdp|finish} HOST -u USER [-a ALIAS] [-k KEY] [--lan CIDR]
#                 [--client auto|xfreerdp3|sdl-freerdp3] [--size WxH|--full] [--share DIR] [--dry-run]
#   setup   stage the installer, open RDP with it shared, then run `finish` when RDP closes
#   rdp     open the optimized RDP session only (client auto: SDL3 on Wayland, else xfreerdp3;
#           --share DIR appears on the PC as \\tsclient\winpc)
#   finish  wait for sshd, test the key, disable password login, write the ssh config entry
# Password: env WINPW (optional; otherwise the client asks). Never printed or stored.
set -euo pipefail

usage() { sed -n '2,9p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }
die() { printf 'error: %s\n' "$*" >&2; exit 1; }

cmd=${1:-}
[[ $cmd == -h || $cmd == --help ]] && { usage; exit 0; }
[[ $cmd == setup || $cmd == rdp || $cmd == finish ]] || { usage >&2; exit 2; }
shift
host=${1:-}
[[ -n $host && $host != -* ]] || { usage >&2; exit 2; }
shift

user= alias= lan= size=1920x1080 full=0 dry=0 client=auto share_dir=
key=$HOME/.ssh/id_ed25519_winpcs
while (($#)); do
  case $1 in
    -u) user=${2:?}; shift 2 ;;
    -a) alias=${2:?}; shift 2 ;;
    -k) key=${2:?}; shift 2 ;;
    --lan) lan=${2:?}; shift 2 ;;
    --client) client=${2:?}; shift 2 ;;
    --share) share_dir=${2:?}; shift 2 ;;
    --size) size=${2:?}; shift 2 ;;
    --full) full=1; shift ;;
    --dry-run) dry=1; shift ;;
    -h | --help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done
[[ -n $user ]] || die "-u USER is required"
alias=${alias:-winpc-${host##*.}}
if [[ -z $lan ]]; then
  [[ $host =~ ^([0-9]+\.[0-9]+\.[0-9]+)\.[0-9]+$ ]] || die "give --lan CIDR for a non-IPv4 host"
  lan=${BASH_REMATCH[1]}.0/24
fi
if [[ $client == auto ]]; then
  if [[ -n ${WAYLAND_DISPLAY:-} ]] && command -v sdl-freerdp3 >/dev/null; then client=sdl-freerdp3
  elif command -v xfreerdp3 >/dev/null; then client=xfreerdp3
  elif command -v sdl-freerdp3 >/dev/null; then client=sdl-freerdp3
  else die "no FreeRDP 3 client found (xfreerdp3 or sdl-freerdp3)"; fi
fi
for c in ssh ssh-keygen "$client"; do command -v "$c" >/dev/null || die "missing command: $c"; done

run() {
  if ((dry)); then printf '+'; printf ' %q' "$@"; printf '\n'; else "$@"; fi
}
ssh_opts=(-i "$key" -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=5)

ensure_key() {
  [[ -f $key ]] && return
  # no passphrase: agents and scripts must be able to log in unattended
  run ssh-keygen -q -t ed25519 -N '' -C "winpcs@$(hostname)" -f "$key"
}

# FreeRDP flags tuned for a LAN: H.264 (AVC444) graphics pipeline, hardware GDI, dynamic
# resolution, no wallpaper, sound in and out, auto-reconnect, TOFU certificate pinning.
rdp() {
  local share=${1:-} a=(
    /v:"$host" /u:"$user" /cert:tofu '/auth-pkg-list:!kerberos'
    /network:lan /bpp:32 /gfx:AVC444 /gdi:hw -wallpaper +fonts
    +dynamic-resolution +auto-reconnect /sound:sys:pulse /microphone:sys:pulse
    /clipboard
  )
  if ((full)); then a+=(/f); else a+=(/size:"$size"); fi
  [[ -n $share ]] && a+=(/drive:winpc,"$share")
  if [[ -n ${WINPW:-} ]]; then
    # /args-from must be the only argument: every flag and the password go through a pipe,
    # one per line, so `ps` never shows the password
    if ((dry)); then printf '+ %s (flags: %s; password from WINPW via /args-from:fd:3)\n' "$client" "${a[*]}"
    else "$client" /args-from:fd:3 3< <(printf '%s\n' "${a[@]}" "/p:$WINPW"); fi
  else
    run "$client" "${a[@]}"
  fi
}

stage() {
  local pub tpl
  if [[ -f $key.pub ]]; then pub=$(<"$key.pub"); else pub='ssh-ed25519 DRYRUN'; fi
  tpl=$(<"$(dirname "${BASH_SOURCE[0]}")/setup-ssh.ps1")
  tpl=${tpl//__PUBKEY__/$pub}
  tpl=${tpl//__LAN__/$lan}
  printf '%s\n' "$tpl" >"$1/setup-ssh.ps1"
}

port_open() { timeout 3 bash -c ">/dev/tcp/$host/22" 2>/dev/null; }

remote_lockdown() {
  # runs on the PC through the key login (an admin ssh session is elevated)
  ssh "${ssh_opts[@]}" -o BatchMode=yes "$user@$host" powershell -NoProfile -Command - <<'PS' || true
$f = Join-Path $env:ProgramData 'ssh\sshd_config'
if (-not (Test-Path "$f.bak-winpc")) { Copy-Item $f "$f.bak-winpc" }
$keep = Get-Content $f | Where-Object { $_ -notmatch '^\s*(PasswordAuthentication|KbdInteractiveAuthentication|PubkeyAuthentication)\s' }
Set-Content -Path $f -Encoding ascii -Value (@('PubkeyAuthentication yes', 'PasswordAuthentication no', 'KbdInteractiveAuthentication no') + $keep)
Restart-Service sshd
PS
}

write_config() {
  local cfg=$HOME/.ssh/config tag="winpc $alias"
  [[ -f $cfg ]] || run touch "$cfg"
  if ((dry)); then echo "+ write '# >>> $tag' block to $cfg"; return; fi
  cp -p "$cfg" "$cfg.bak-winpc"
  awk -v s="# >>> $tag >>>" -v e="# <<< $tag <<<" '$0==s{skip=1} !skip{print} $0==e{skip=0}' "$cfg" >"$cfg.tmp"
  cat >>"$cfg.tmp" <<CFG
# >>> $tag >>>
Host $alias
  HostName $host
  User $user
  IdentityFile $key
  IdentitiesOnly yes
  PasswordAuthentication no
  StrictHostKeyChecking accept-new
  ServerAliveInterval 30
# <<< $tag <<<
CFG
  chmod 600 "$cfg.tmp"
  mv "$cfg.tmp" "$cfg"
}

finish() {
  ensure_key
  if ((dry)); then
    echo "+ wait for $host:22, test key login, disable password login, write ssh config ($alias)"
    write_config
    return
  fi
  local i err
  for i in {1..20}; do port_open && break || sleep 3; done
  port_open || die "$host:22 is closed; run setup-ssh.ps1 on the PC, then: $0 finish $host -u $user"
  ssh "${ssh_opts[@]}" -o BatchMode=yes -o PasswordAuthentication=no "$user@$host" 'echo key-login-ok' ||
    die "key login failed; check the PC's setup-ssh.ps1 output, then rerun finish"
  remote_lockdown
  sleep 3
  err=$(ssh -o BatchMode=yes -o PreferredAuthentications=password -o PubkeyAuthentication=no \
    -o ConnectTimeout=5 "$user@$host" true 2>&1 || true)
  [[ $err == *password* ]] && echo "warning: password login still offered: $err" >&2
  write_config
  ssh "${ssh_opts[@]}" -o BatchMode=yes "$alias" 'echo ssh-alias-ok'
  echo "done: ssh $alias"
}

setup() {
  ensure_key
  d=$(mktemp -d "${TMPDIR:-/tmp}/winpc.XXXXXX")
  trap 'rm -rf "${d:?}"' EXIT
  stage "$d"
  if command -v xclip >/dev/null && [[ -n ${DISPLAY:-} ]] && ((!dry)); then
    printf '%s' 'powershell -ExecutionPolicy Bypass -File \\tsclient\winpc\setup-ssh.ps1' | xclip -selection clipboard
  fi
  cat <<MSG
In the RDP session, open PowerShell and paste (already on the clipboard):
  powershell -ExecutionPolicy Bypass -File \\\\tsclient\\winpc\\setup-ssh.ps1
Accept the UAC prompt, wait for "Done", then close the RDP window.
MSG
  rdp "$d"
  finish
}

case $cmd in
  setup) setup ;;
  rdp) rdp "$share_dir" ;;
  finish) finish ;;
esac
