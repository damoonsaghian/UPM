from gi.repository import Gio as gio
from gi.repository import Gtk as gtk
from gi.repository import Adw as adw

def notifications_bar() -> gtk.Widget:
	box = gtk.Box(spacing=5)
	
	# temporary show the message on the bar
	# after that just show app icon and the number of notifications (if there are more than one)
	# https://specifications.freedesktop.org/notification/latest/protocol.html
	# https://github.com/mk-fg/notification-thing
	# https://github.com/halhen/statnot
	
	# alerts (important notifications like clock alerts, or public emergency warnings):
	# , the message remains
	# , it blinks
	# , display is powered on
	# , alert sound is played repeatedly until user input
	# https://invent.kde.org/webapps/foss-public-alert-server/
	
	return box

def notifications_list() -> gtk.Widget:
	# https://specifications.freedesktop.org/notification/latest/protocol.html
	# https://github.com/ErikReider/SwayNotificationCenter
	# https://github.com/mk-fg/notification-thing
	# https://github.com/halhen/statnot
	
	box = gtk.Box(
		homogeneous=True,
		spacing=10,
		margin_top=5,
		margin_bottom=5,
		margin_start=5,
		margin_end=5
	)
	
	return gtk.ScrolledWindow(child=box)
