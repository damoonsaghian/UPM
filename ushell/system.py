from gi.repository import Gio as gio
from gi.repository import Gtk as gtk
from gi.repository import Adw as adw

from .menu import Menu

# each item has an icon, a name, and an action
# the action can be a function (which will be called)
# or another list model, which will be viewed in a new NavigationView

def session():
	...
	# lock
	# suspend: loginctl suspend
	# exit: swaymsg exit
	# reboot: loginctl reboot
	# poweroff: loginctl poweroff
	
	# before shutdown/suspend run "fstrim <mount-point>" for devices supporting unqueued trim
	# [ "$(cat /sys/block/"$device"/queue/discard_granularity)" -gt 0 ] &&
	# [ "$(cat /sys/block/"$device"/queue/discard_max_bytes)" -lt 2147483648 ] &&
	# https://systemd.io/INHIBITOR_LOCKS/
	
	# if "inhibit suspend" is active, or there is high network activity, and a shutdown is requested,
		# lock the session, notice the user, and ask to confirm
	# wait for the inhibition and network activity to end, then do shutdown/restart/suspend
	# https://systemd.io/INHIBITOR_LOCKS/

def con_wifi():
	...
	# connect
	# remove
	
	# device =
	# ssid =
	# answer =
	
	# connect
	#print('select a device:'
	#device_list="$(iwctl device list | tail --line=+5 | cut -c 7-)"
	#device="$(menu "$device_list" | { read -r first _; echo "$first"; })"
	#
	#iwctl station "$device" scan
	#echo 'select a network to connect:'
	#ssid_list="$(iwctl station "$device" get-networks | tail --line=+5 | cut -c 7-)"
	#ssid="$(menu "$ssid_list" | { read -r first _; echo "$first"; })"
	#iwctl station "$device" connect "$ssid"
	
	# remove
	#echo 'select a network to remove:'
	#ssid_list="$(iwctl known-networks list | tail --line=+5 | cut -c 7-)"
	#ssid="$(menu "$ssid_list" | { read -r first _; echo "$first"; })"
	#
	#echo "remove \"$ssid\"?"
	#answer="$(menu "no\nyes")"
	#[ "$answer" = yes ] || exit
	#
	#doas iwctl known-networks "$ssid" forget
	
	# WIFI using nmcli:
	# ; nmcli dev wifi
	# ; nmcli --ask dev wifi con <ssid>
	# to disconnect from a WIFI network:
	# ; nmcli con down id <ssid>
	
	# nmcli connection add olpc-mesh
	# https://wiki.archlinux.org/title/Ad-hoc_networking
	# can actually replace both hotspot and wifi-p2p (wifi direct)
	# nmcli device wifi hotspot
	# 	https://wiki.archlinux.org/title/NetworkManager#Sharing_internet_connection_over_Wi-Fi
	# nmcli connection add wifi-p2p

def con_cell():
	...
	# https://gitlab.freedesktop.org/mobile-broadband/ModemManager

# use nmcli for bluetooth connection or:
# https://wiki.alpinelinux.org/wiki/Bluetooth#Pairing_with_bluetoothctl
def con_bluetooth():
	...
	#local mode= device=
	
	# https://forum.endeavouros.com/t/how-to-script-bluetoothctl-commands/18225/10
	# https://gist.github.com/RamonGilabert/046727b302b4d9fb0055
	# "echo '' | ..." or expect
	#
	# https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/test/simple-agent
	# https://ukbaz.github.io/howto/python_gio_1.html
	# https://git.kernel.org/pub/scm/bluetooth/bluez.git/tree/doc/device-api.txt
	
	#mode="$(menu "add\nremove")"
	
	#if [ "$mode" = remove ]; then
	#	bluetoothctl scan on &
	#	sleep 3
	#	echo "select a device:"
	#	device_list="$(bluetoothctl devices)"
	#	device="$(menu "$device_list" | { read -r _first mac_address; echo "$mac_address"; })"
	#	
	#	if bluetoothctl --agent -- pair "$device"; then
	#		bluetoothctl trust "$device"
	#		bluetoothctl connect "$device"
	#	else
	#		bluetoothctl untrust "$device"
	#	fi
	#fi
	
	#if [ "$mode" = remove ]; then
	#	echo "select a device:"
	#	device_list="$(bluetoothctl devices)"
	#	device="$(menu "$device_list" | { read -r _first mac_address; echo "$mac_address"; })"
	#	doas bluetoothctl disconnect "$device"
	#	doas bluetoothctl untrust "$device"
	#fi

def con_radio_devices():
	...
	# wifi, cellular, bluetooth, gps
	#local lines= device= action=
	
	#lines="$(rfkill -n -o "TYPE,SOFT,HARD")"
	#lines="$(printf "all\n%s" "$lines")"
	#echo 'select a radio device:'
	#device="$(menu "$lines" | cut -d " " -f1)"

	#action="$(menu "block\nunblock")"
	#doas rfkill "$action" "$device"
}

def con_router():
	...
	# https://wiki.archlinux.org/title/Router
	# https://developers.redhat.com/blog/2018/10/22/introduction-to-linux-interfaces-for-virtual-networking#veth
	
	# ask for add/remove
	# if remove:
	# , show the out devices
	# , ask for the name of devices (or all)
	# , remove the devices from ifupdown-ng config, and from Connman unmanaged
	# if add:
	# , ask for the name of devices to add
	# , put the devices in connman unmanaged
	# , install busybox-extras (for udhcpd)
	# , run a dhcp server on them, using ifupdown-ng (https://github.com/ifupdown-ng/ifupdown-ng/tree/main/doc)
	
	# if the device is a wireless LAN (ie we want a wifi access point)
	# if there is only one wifi device, create a virtual one (concurrent AP-STA mode)
	# https://wiki.archlinux.org/title/software_access_point
	# https://variwiki.com/index.php?title=Wifi_NetworkManager#WiFi_STA.2FAP_concurrency
	# activate AP mode on it, using iwd
	# http://blog.hoxnox.com/gentoo/wifi-hotspot.html
	# https://wiki.alpinelinux.org/wiki/Wireless_AP_with_udhcpd_and_NAT
	# when removing a wireless device, disable AP mode, and delete the virtual device (if any)
	
	#echo -n '[Match]
	#Type=wlan
	#WLANInterfaceType=ap
	#[Network]
	#Address=0.0.0.0/24
	#DHCPServer=yes
	#IPMasquerade=both
	#' > /etc/systemd/network/80-wifi-ap.network
	# https://hackaday.io/project/162164/instructions?page=2
	# https://raspberrypi.stackexchange.com/questions/133403/configure-usb-wi-fi-dongle-as-stand-alone-access-point-with-systemd-networkd
	# https://man.archlinux.org/man/core/systemd/systemd.netdev.5.en

def con_vpn():
	...
	# VPN
	# https://fedoramagazine.org/systemd-resolved-introduction-to-split-dns/
	# https://blogs.gnome.org/mcatanzaro/2020/12/17/understanding-systemd-resolved-split-dns-and-vpn-configuration/

def connections():
	...
	# https://networkmanager.dev/docs/
	# https://networkmanager.dev/docs/api/latest/nmcli.html
	# https://wiki.archlinux.org/index.php/NetworkManager
	
	# https://github.com/hyprltm/hyprltm-net
	
	# WiFi
	# cellular
	# Bluetooth
	# radio
	# router
	# vpn

def display():
	...
	# screenshot/screenrecord
	# when panel is opened, make a mark; the video will be trimed to the last mark, when recording is finished
	# grim -o "$$HOME/.cache/screen.png" | wl-copy --type text/uri-list "file://$$HOME/.cache/screen.png"
	
	# brightness auto/manual
	# https://github.com/FedeDP/Clight
	
	# scale

def timezone():
	...
	# "$HOME"/.config/tz
	
	# show date beside each timezone
	
	#local tzdata_path="$script_dir"/tzdata
	## when codev-util is not installed using its SPMbuild.sh script:
	#[ -d "$tzdata_path" ] || tzdata_path=/usr/share/zoneinfo/right
	#
	#if [ "$1" = set ]; then
	#	tz="$2"
	#	ln -s -f "$tzdata_path/$tz" "$HOME/.config/tz"
	#elif [ "$1" = continents ]; then
	#	ls -1 -d "$tzdata_path"/*/ | cut -d / -f5
	#elif [ "$1" = cities ]; then
	#	ls -1 "$tzdata_path/$2"/* | cut -d / -f6
	#	echo "usage:"
	#	echo "	tz set <offset|city/continent>"
	#	echo "	tz continents"
	#	echo "	tz cities <continent>"
	#fi
	
	#net_tz_continent="$(echo "$net_tz" | cut -d / -f1)"
	#net_tz_city="$(echo "$net_tz" | cut -d / -f2)"
	
	# show the list produced by "tz continents"; select $tz_net_continent as default
	#continet=
	# show the list produced by "tz city $continent"; select $net_tz_city as default
	#city=
	#tz set "$continent/$city"

def password():
	...
	# user password, root password, root encryption password
	# use "sudo passwd home", because we do not want to use PAM support of passwd

def packages():
	...
	#mode="$(menu "upgrade\nremove\ninstall UPM Linux")"
	
	# doas upm
	
	# make installer
	#[ -z "$ARCH" ] && ARCH="$(uname --machine)"
	# bsdtar -C "$target_dir" -xf "$iso_file_path"
	# printf "g\nn\n1\n\n\nt\nuefi\nw\nq\n" | sudo fdisk -w always /dev/sdX
	# sudo mkfs.vfat -F 32 "/dev/sdX1"
	# export target=/run/user/$(id -u)/mounts/sdX1
	# mkdir -p $target
	# sudo mount -o uid=$(id -u),gid=$(id -g) /dev/sdX1 $target
	# copy files to $target
	# sudo umount $target
	
	# fwupd
	# boot'firmware updates need special care
	# unless there is a read'only backup, firmware update is not a good idea
	# so warn and ask the user if she wants the update
	# doas fwupdmgr get-devices
	# doas fwupdmgr refresh
	# doas fwupdmgr get-updates
	# doas fwupdmgr update
	
	# if the content of "$spm_dir/status" is "error", turn "packages" and the "update" item under it, red
	
	# add section: some suggested apps
	
	#[ "$mode" = remove ] && {
	#	package_name_list="$(spm list)"
	#	package_name="$(menu "$package_name_list" | { read -r first _rest; echo "$first"; })"
	#	printf "remove \"$package_name\"?"
	#	answer="$(menu "no\nyes")"
	#	[ "$answer" = yes ] || exit
	#}
	#spm "$mode" "$package_name" "$package_name"
	#
	#[ "$mode" = "install SPM Linux" ] && # if not already running, create a gtkvte and run: spm spmlinux
	
	# boot'firmware updates need special care
	# unless there is a read'only backup, firmware update is not a good idea
	# so warn and ask the user if she wants the update
	# doas fwupdmgr get-devices
	# doas fwupdmgr refresh
	# doas fwupdmgr get-updates
	# doas fwupdmgr update
	# during update:
	# [ ! -f /tmp/fwupdmgr-status ] &&
	# 	fwupdmgr refresh -y >/dev/null 2>&1 &&
	# 	fwupdmgr get-updates -y >/dev/null 2>&1 &&
	# 	touch /tmp/fwupdmgr-status
	#if [ -f /tmp/fwupdmgr-status ] || {
	#	fwupdmgr refresh -y >/dev/null 2>&1 &&
	#	fwupdmgr get-updates -y >/dev/null 2>&1
	#}; then
	#	echo "firmware updates are available"
	#	echo "flashing firmware updates can break the system if interupted"
	#	echo "apply firmware updates anyway? (y/N) "
	#	read -r ans
	#	[ "$ans" = y ] && fwupdmgr update
	#fi

def backup():
	...
	# home dir backup is done on a LUKS encrypted BTRFS formated device
	# use the luks header of root device
	# luksHeaderBackup <device> --header-backup-file <file>
	# luksHeaderRestore <device> --header-backup-file <file>
	#
	# dot directories will be synced
	# each project group is a separate subvolume, and its backup is done using btrfs send/receive
	# https://wiki.tnonline.net/w/Btrfs/Send
	#
	# when a backup device is connected run backup automatically
	# show the procedure in status bar
	#
	# backup procedure:
	# decrypt (/var/luks/key) and mount the storage device, then sync it with home dir
	# notes:
	# if there is not enough space, try to backup the most number of projects possible
	# each time a new backup is created, the number stored in .data/backups will be increased
	# this number will be decreased when removing a project from backup
	# when creating a new backup, the projects with least number of backups will take priority
	# do not follow mounts
	# in case of bit rot, try to repair
	#
	# when restoring a backup, check its gnunet url, and download and merge that, if it's newer
	#
	# backup through gnunet F2F
	# there is a timer that automatically syncs project groups, through this F2F network
	# if there are more than two devices, the whole data is distributed such that if one device fails,
	# 	the others contain the whole data
	# if a device is removed, and the remaining ones can't hold at least two copies, show a warning

def setup_system(naview :adw.NavigationView):
	menu = Menu()
	# session
	# connections
	# display
	# timezone
	# passwords
	# packages (install, remove, update, create an installation media)
	# backup (create, restore)
	
	system_page = gtk.NavigationPage(child=menu, tag='system', title='system')
	system_page.add_child(gtk.HeaderBar())
	naview.add(system_page)
