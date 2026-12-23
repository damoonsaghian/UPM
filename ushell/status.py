from datetime import datetime

from gi.repository import Gio as gio
from gi.repository import Gtk as gtk
from gi.repository import Adw as adw

def status_bar() -> gtk.Widget:
	box = gtk.Box(spacing=5)
	
	# https://github.com/jorchube/monitorets
	# https://github.com/v81d/wattage
	# https://github.com/Steve-Tech/YAFI
	# https://github.com/Nokse22/inspector
	# https://gitlab.gnome.org/GNOME/gnome-usage
	# https://github.com/JakeStanger/ironbar
	
	# screen recorder indicator
	# watch for $HOME/.cache/swaycap/screen.mp4
	# if it's open, show red circle
	# if exists but not open, show red square
	# if does not exist, shoe nothing
	
	# cam
	# visible only when it's active
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/camera.js
	
	# audio (pipewire output)
	# if audio out device is not dummy, show icon
	# 0: muted icon
	# 1 to 80: low icon
	# 80 to 99: medium icon
	# 100: high icon
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/volume.js
	
	# mic (pipewire input)
	# https://github.com/xenomachina/i3pamicstatus
	
	# bluetooth
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/bluetooth.js
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/bluetooth.py
	
	# wifi
	# if exists, show icon
	# 0 to 20: none icon
	# 20 to 50: weak icon
	# 50 to 80: ok icon
	# 80 to 90: good icon
	# 90 to 100: excellent icon
	# https://wireless.wiki.kernel.org/en/users/documentation/iw
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/wifi.py
	
	# cell
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/wwan.py
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/wwan_status.py
	
	# gnunet
	# icon's color indicates average speed (download+upload) in the last 30 seconds:
	# , 0 to 10 kB/s: white icon
	# , 10 kbs to 100 kB/s: yellow icon
	# , 100 kbs to 1 MB/s: green icon
	# , greater than 1 MB/s: blue icon
	# show upload speed, and total upload since boot, in the top index
	# show download speed, and total download since boot, in the bottom index
	# when there is upload/download make the icon green
	
	# internet
	# https://doc.qt.io/qt-6/qml-qtnetwork-networkinformation.html
	# icon's color indicates average speed (download+upload) in the last 30 seconds:
	# , 0 to 10 kB/s: white icon
	# , 10 kbs to 100 kB/s: yellow icon
	# , 100 kbs to 1 MB/s: green icon
	# , greater than 1 MB/s: blue icon
	# show upload speed, and total upload since boot, in the top index
	# show download speed, and total download since boot, in the bottom index
	# when there is upload/download make the icon green
	# online status
	# https://github.com/AstraExt/astra-monitor/tree/main/src/network
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/netdata.py
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/net_rate.py
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/network.js
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/rfkill.js
	# https://github.com/AlynxZhou/gnome-shell-extension-net-speed/blob/master/extension.js
	# https://github.com/rishuinfinity/InternetSpeedMonitor/blob/master/src/extension.js
	# https://github.com/eeeeeio/gnome-shell-extension-nano-system-monitor/blob/master/src/extension.js
	# active_net_device="$(networkctl list | grep routable | { read -r _ net_dev _; echo $net_dev; })"
	# [ -n "$active_net_device" ] && {
	# 	read -r internet_rx < "/sys/class/net/$active_net_device/statistics/rx_bytes"
	# 	read -r internet_tx < "/sys/class/net/$active_net_device/statistics/tx_bytes"
	# 	internet_total=$(( (internet_rx + internet_tx)/100000 ))
	# 	
	# 	internet_speed=$(( (internet_total - last_internet_total) / interval ))
	# 	last_internet_total=$internet_total
	# 	
	# 	# if there was network activity in the last 60 seconds, set color to green
	# 	internet_speed_average=$(( (internet_speed + internet_speed_average*lmaf) / (lmaf+1) ))
	# 	[ "$internet_speed_average" = 0 ] || internet_icon_foreground_color="foreground=\"green\""
	# 	
	# 	# each 20 seconds check for online status
	# 	internet_online=1
	# 	[ "$internet_online" = 0 ] && internet_icon_foreground_color='foreground="red"'
	# 	
	# 	internet_speed="$(( internet_speed/10 )).$(( internet_speed%10 ))"
	# 	internet_total="$(( internet_total/10000 )).$(( (internet_total/1000)%10 ))"
	# 	internet="$internet_total<span $internet_icon_foreground_color>  </span>$internet_speed"
	# }
	
	# cpu cores
	# show as gray vertical bars updated every second
	# https://github.com/AstraExt/astra-monitor/tree/main/src/processor
	# https://gitlab.gnome.org/GNOME/gnome-usage/-/blob/main/src/cpu-monitor.vala
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/sysdata.py
	# https://github.com/fcaballerop/simple-monitor-gnome-shell-extension/blob/main/extension.js
	# https://github.com/eeeeeio/gnome-shell-extension-nano-system-monitor/blob/master/src/extension.js
	
	# memory
	# white vertical bar
	# when it reaches above 90%, it blinks
	# https://github.com/AstraExt/astra-monitor/tree/main/src/memory
	# https://gitlab.gnome.org/GNOME/gnome-usage/-/blob/main/src/memory-monitor.vala
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/sysdata.py
	# https://github.com/fcaballerop/simple-monitor-gnome-shell-extension/blob/main/extension.js
	# https://github.com/eeeeeio/gnome-shell-extension-nano-system-monitor/blob/master/src/extension.js
	#
	# import re
	# with open('/proc/meminfo') as mem_info_file:
	# 	mem_info = mem_info_file.read()
	# 	mem_total = re.compile(r"MemTotal:\s+(\d+) kB").match(mem_info)
	# 	mem_total = int(mem_total)
	# 	mem_available = re.compile(r"MemAvailable:\s+(\d+) kB").match(mem_info)
	# 	mem_available = int(mem_available)
	# 	mem_usage = (mem_total - mem_available) / mem_total
	
	# storage devices activity
	# writing: red icon
	# reading: yellow icon
	# reading and writing: orange icon
	# if there is no read/write now, but there was one in the last 15 seconds, dim the corresponding color
	# https://github.com/AstraExt/astra-monitor/tree/main/src/storage
	# https://unix.stackexchange.com/questions/55212/how-can-i-monitor-disk-io
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/diskdata.py
	
	# # battery: if exist, show icon
	# https://wiki.archlinux.org/title/Laptop
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/system.js
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/battery_level.py
	# https://pkgs.chimera-linux.org/package/current/main/x86_64/upower
	# 	https://upower.freedesktop.org/docs/
	# https://www.kernel.org/doc/html/latest/power/power_supply_class.html
	# if [ -e /sys/class/power_supply/BAT0 ]; then
	# 	# /sys/class/power_supply/BAT0/capacity
	# 	# /sys/class/power_supply/BAT0/status
	# 	# https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-class-power
	# fi
	
	time_indicator = gtk.Label(datetime.now().strftime("%H:%M"))
	box.append(time_indicator)
	gio.File.new_for_path("/sys/class/rtc/rtc0/time").monitor_file().connect(
		'changed',
		lambda *_: time_indicator.set_label(datetime.now().strftime("%H:%M"))
	)
	# monitor "$TZ" file and network timezone
	# when one is changed check if they don't match, show the system timezone too: "%H:%M %Z"
	# get current location from GeoClue
	# 	https://www.freedesktop.org/software/geoclue/docs/gdbus-org.freedesktop.GeoClue2.Location.html
	# get timezone from location
	# 	https://lazka.github.io/pgi-docs/GeocodeGlib-2.0/index.html
	# if [ -e "$HOME/.config/tz" ]; then
	# 	doas -u nu ln -s "$tzdata_path/$continent/$city" /nu/.cache/system/tz-guess
	# else
	# 	doas -u nu ln -s "$tzdata_path/$continent/$city" /nu/.config/tz
	# fi
	# waits for the location updated signal from GeoClue, then repeat
	
	return box

def status_list() -> gtk.Widget:
	box = gtk.Box(
		orientation=gtk.Orientation.VERTICAL,
		spacing=10,
		margin_top=5,
		margin_bottom=5,
		margin_start=5,
		margin_end=5
	)
	
	date = gtk.Label(datetime.now().strftime("%Y-%m-%d %a"))
	box.append(date)
	gio.File.new_for_path("/sys/class/rtc/rtc0/date").monitor_file().connect(
		'changed',
		lambda *_: date.set_label(datetime.now().strftime("%Y-%m-%d %a"))
	)
	# when system sidebar is visible connect the signal, and when not disconnect it
	#
	# if "$TZ" file and network timezone don't match:
	# 	show the date and time in net timezone under the one in system timezone
	# datetime_net_tz = gtk.Label(datetime.now().strftime("%Y-%m-%d %a %H:%M %Z"))
	#
	# also show date and time in UTC timezone and Persian calendar
	# show time only if system timezone is not UTC: year-month-day [time]
	# the epoch is secularized by adding 6000 years to it, which covers early civilizations
	# https://github.com/ilius/starcal
	# https://github.com/omid/Persian-Calendar-for-Gnome-Shell/blob/master/PersianCalendar%40oxygenws.com/PersianDate.js
	
	# https://github.com/jorchube/monitorets
	# https://github.com/v81d/wattage
	# https://github.com/Steve-Tech/YAFI
	# https://github.com/Nokse22/inspector
	# https://gitlab.gnome.org/GNOME/gnome-usage
	# https://github.com/JakeStanger/ironbar
	
	# gtk.ToggleButton
	
	# bluetooth
	# https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/ui/status/bluetooth.js
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/bluetooth.py
	
	# name of connected wifi and cell
	# https://wireless.wiki.kernel.org/en/users/documentation/iw
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/wifi.py
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/wwan.py
	# https://github.com/ultrabug/py3status/blob/master/py3status/modules/wwan_status.py
	
	return gtk.ScrolledWindow(child=box)
