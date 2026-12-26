# creates a Chimera Linux based system, with Ushell and Uni as the user interface

set -e
script_dir="$(dirname "$(readlink -f "$0")")"

[ $(id -u) = 0 ] || {
	state_dir="$XDG_STATE_HOME"
	[ -z "$state_dir" ] && state_dir="$HOME"/.local/state
	mkdir -p "$state_dir"/upm
	
	# obtain gnunet namespaces from "$script_dir"/../.data/gnunet
	# and put it into "$state_dir"/upm/config (as default namespace)
	gnunet_namespace="$(cat "$scripr_dir"/../.data/gnunet/namespace)"
	if [ -n "$gnunet_namespace" ]; then
		echo "$gnunet_namespace" > "$state_dir"/upm/config
		python3 "$script_dir"/upm.py install "$gnunet_namespace" upm
	fi
	
	cp "$script_dir"/upm.sh "$HOME"/.local/bin/upm
	chmod +x "$HOME"/.local/bin/upm
	
	# crond user service
	# echo '* * * * * ID=autoupdate FREQ=1d/5m autoupdate' > "$HOME"/.config/cron.d/autoupdate
}

# when "$0" is not "upm", the installer is runing in Chimera Linux, not Unics, so:
# , there is no upm on the system, use apk
# , copy ../upm and ../ushell

#while ! ping -c 2 -w 5 ping.archlinux.org; do
#	nmcli d wifi list
#	printf "enter the desired SSID: "
#	read -r ssid
#	nmcli d wifi connect "$ssid"
#done

# obtain gnunet namespaces from "$script_dir"/../.data/gnunet
# and put it into "$new_root"/var/lib/upm/config (as default namespace)

echo; echo "available storage devices:"
lsblk --nodep -o NAME,SIZE,MODEL | while read -r line; do printf "\t$line\n"; done
printf "enter the name of the target device for installation: "
read -r target_device
[ -e /sys/block/"$target_device" ] || {
	echo "there is no storage device named \"$target_device\""
	exit 1
}
printf "WARNING! all the data on \"/dev/$target_device\" will be erased; continue? (y/N) "
read -r answer
[ "$answer" = y ] || exit

# format a storage device for installing the new system
#new_root="$(mktemp -d /run/user/"$(id -u)"/new_root.XXX)"
#. "$script_dir"/install-mkfs.sh

sfdisk --quiet --wipe always --label gpt "/dev/$target_device" <<-EOF
size=260M, type=uefi
,
EOF
target_partitions="$(echo /sys/block/"$target_device"/"$target_device"* | sed -n "s/\/sys\/block\/$target_device\///pg")"
target_partition1="$(echo "$target_partitions" | cut -d " " -f1)"
target_partition2="$(echo "$target_partitions" | cut -d " " -f2)"

mkfs.vfat -F 32 /dev/"$target_partition1"
mkfs.btrfs -f /dev/"$target_partition2"

# to prevent tampering, encrypt the root partition
# the key is provided by TPM only when the signatures of the bootloader, kernel and initramfs are valid
# bootup.sh
# tpm-getkey.sh
# tpm2-tools cryptsetup

new_root=/media/root
mkdir "$new_root"
mount /dev/"$target_partition2" "$new_root"
mkdir "$new_root"/boot
mount /dev/"$target_partition1" "$new_root"/boot
mkdir "$new_root"/etc
genfstab -U "$new_root" > "$new_root"/etc/fstab

case "$(uname -m)" in
x86*)
	cpu_vendor_id="$(cat /proc/cpuinfo | grep vendor_id | head -n1 | sed -n "s/vendor_id[[:space:]]*:[[:space:]]*//p")"
	[ "$cpu_vendor_id" = AuthenticAMD ] && ucode_pkg=ucode-amd
	[ "$cpu_vendor_id" = GenuineIntel ] && ucode_pkg=ucode-intel
;;
esac

chimera-bootstrap "$new_root" systemd-boot $ucode_pkg linux-stable base-full-kernel base-full-firmware \
	base-full-core chrony nyagetty util-linux-dmesg util-linux-zramctl \
	util-linux-fdisk util-linux-fstrim util-linux-mkfs btrfs-progs dosfstools exfatprogs \
	bluez networkmanager modemmanager iputils dnsmasq geoclue geocode-glib libgweather iio-sensor-proxy-meta \
	base-full-session pipewire bash-completion less nano opendoas fwupd \
	fonts-noto fonts-noto-emoji-ttf fonts-noto-sans-cjk fonts-source-code-pro-otf \
	sway swayidle lisgd xdg-desktop-portal-gnome fcitx5 gtk4-layer-shell python-gobject \
	libadwaita gtksourceview libspelling libspiel gst-plugins-good gst-plugins-rs gst-libav vte-gtk4 \
	poppler-glib-libs webkitgtk4 libtorrent-rasterbar-python gnome-console

# high'performance linker
# https://github.com/rui314/mold
# https://pkgs.chimera-linux.org/package/current/main/x86_64/mold

chimera-chroot "$new_root" update-initramfs -c -k all
chimera-chroot "$new_root" bootctl install
chimera-chroot "$new_root" gen-systemd-boot

# zram swap
cat <<-'EOF' > "$new_root"/usr/local/share/zram-swap.sh
modprobe zram
zramctl /dev/zram0 --algorithm zstd --size "$(($(grep -Po "MemTotal:\s*\K\d+" /proc/meminfo)/2))KiB"
mkswap -U clear /dev/zram0
swapon --discard --priority 100 /dev/zram0
fi
EOF
echo 'type = scripted
command = /usr/bin/sh /usr/local/share/zram-swap.sh
depends-on = early-prepare.target
depends-on = early-devd
before = early-fs-pre.target
' > "$new_root"/usr/local/lib/dinit.d/zram-swap
chimera-chroot "$new_root" dinitctl enable zram-swap

# https://github.com/linrunner/TLP
# no perl
# https://linrunner.de/tlp/
# rfkill wwan when wifi is connected; reenable it when wifi is disconnected
# rfkill wifi and wwan, when lan is connected; reenable them when lan is disconnected

# to prevent bad USB attacks treat USB input devices as temporary means to set the Bluetooth input devices
# once a Bluetooth keyboard is connected, block all USB input devices
#
# to prevent BadUSB, write udev rules that once a bluetooth keyboard is connected,
# blocks usb (excluding btusb) input devices (keyboard, mouse, michrophone),
# https://manned.org/man/udev
# https://www.reactivated.net/writing_udev_rules.html

# implement a parent control service, which needs root password for activation and deactivation
# it runs as user "parent" (create if does not exist) and reports (through gnunet f2f) various data
# including the status of the device (so the parent will know if the os is replaced)

# if gnunet package is not available in Chimera, build it
# https://git.gnunet.org/gnunet.git/tree/src
# gnunet.conf
#	[hostlist]
#	# Options:
#	# -p : provide a hostlist as a hostlist servers
#	# -b : bootstrap using configured hostlist servers
#	# -e : enable learning advertised hostlists
#	# -a : advertise hostlist to other servers
#	OPTIONS = -b -e -a -p

chimera-chroot "$new_root" dinitctl enable networkmanager
chimera-chroot "$new_root" dinitctl enable bluetoothd

echo -n '[main]
auth-polkit=false
' > "$new_root"/etc/NetworkManager/conf.d/any-user.conf

ln -s /usr/bin/doas "$new_root"/usr/local/bin/sudo

# upm wrapper around apk
cat <<-'EOF' > "$new_root"/usr/local/bin/upm
EOF
chmod +x "$new_root"/usr/local/bin/upm
echo 'permit nopass nu cmd /usr/local/bin/upm' > "$new_root"/etc/doas.d/upm.conf
# cronie for auto update

echo; echo "set root password"
while ! chimera-chroot "$new_root" passwd; do
	echo "please retry"
done

# create normal user
chimera-chroot "$new_root" useradd --base-dir / --create-home --shell /usr/local/bin/ushell nu
echo; echo "set lock'screen password"
while ! chroot "$new_root" passwd nu; do
	echo "please retry"
done
echo 'permit nu cmd /usr/bin/passwd args nu' > "$new_root"/etc/doas.d/passwd.conf

# set autologin for tty1 and tty2
echo 'GETTY_ARGS="$GETTY_ARGS --autologin nu"' > "$new_root"/etc/default/agetty-tty1
cp "$new_root"/etc/default/agetty-tty1 "$new_root"/etc/default/agetty-tty2

cat <<-'EOF' > "$new_root"/etc/bash/bashrc.d/prompt.sh
PS1='\[$(
IFS="[;" read -p $"\e[6n" -d R -rs _ _ line _
[ "$line" = 1 ] || echo
printf "\e[90m─ ${PWD} "
printf "%0.s─" $(seq 1 $((COLUMNS - ${#PWD} - 3)) )
printf "\e[0m"
)\]\n'
PS2=""
PS0="\e[90m─\e[0m\n"
EOF

# mono'space fonts:
# , wide characters are forced to squeeze
# , narrow characters are forced to stretch
# , bold characters don't have enough room
# proportional fonts for code (quasi-proportional fonts):
# , generous spacing
# , large punctuation
# , and easily distinguishable characters
# , while allowing each character to take up the space that it needs
# Iosevka Aile (just change "I" character)
# "https://github.com/iaolo/iA-Fonts/tree/master/iA%20Writer%20Quattro" (just change "I" character)
#
# monospace font is still needed for terminal emulator
# https://github.com/adobe-fonts/source-code-pro

echo 'permit nopass nu cmd /usr/bin/lisgd' > "$new_root"/etc/doas.d/lisgd.conf

printf "[preferred]
default=wlr;gnome;gtk
# see bug #1126181
org.freedesktop.impl.portal.Inhibit=none
" > "$new_root"/usr/local/share/xdg-desktop-portal/sway-portals.conf

# if "$0" is upm, just install ushell and uni and skip to the message at the end

script_dir="$(dirname "$(readlink -f "$0")")"

cp -r "$script_dir"/ushell "$new_root"/usr/local/share/
chmod +x "$new_root"/usr/local/share/ushell/0.sh
ln -s /usr/local/share/ushell/0.sh "$new_root"/usr/local/bin/ushell

cp -r "$script_dir"/uni "$new_root"/usr/local/share/
chmod +x "$new_root"/usr/local/share/uni/usm.sh
ln -s /usr/local/share/uni/usm.sh "$new_root"/usr/local/bin/usm
echo 'permit nopass nu cmd /usr/local/bin/usm' > "$new_root"/etc/doas.d/usm.conf

mkdir -p "$new_root"/usr/local/share/applications
echo '[Desktop Entry]
Name=Uni
Icon=uni
Exec=python /usr/local/share/uni/1.py
StartupNotify=true
Type=Application
Categories=Development;
' > "$new_root"/usr/local/share/applications/uni.Uni.desktop
echo '[Desktop Entry]
Name=UniLock
Exec=python /usr/local/share/uni/1.py
StartupNotify=true
Type=Application
NoDisplay=true
' > "$new_root"/usr/local/share/applications/uni.UniLock.desktop
mkdir -p "$new_root"/usr/local/share/icons/hicolor/scalable/apps
cp "$script_dir"/.data/icon.svg "$new_root"/usr/local/share/icons/hicolor/scalable/apps/uni.svg

echo; echo "installation completed successfully"
printf "reboot the system? (Y/n) "
read -r ans
[ "$ans" != n ] && [ "$ans" != no ] && reboot
