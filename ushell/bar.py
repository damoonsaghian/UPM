import cairo

from gi.repository import GLib as glib
from gi.repository import Gio as gio
from gi.repository import Gtk as gtk
from gi.repository import Gtk4LayerShell as gls

from .notifications import notifications_bar
from .status import status_bar

def on_super_press(bar_window :gtk.Window, timer :glib.Timer):
	timer.start()
	gls.set_layer(bar_window, gls.Layer.OVERLAY)

def on_super_release(bar_window :gtk.Window, timer :glib.Timer):
	timer.stop()
	
	if timer.elapsed(0) < 2:
		gio.Subprocess(argv=[
			'dbus-send', '--dest=ushell.Ushell', '/ushell/Ushell', 'ushell.Ushell.Paneltoggle'
		])
	else:
		gls.set_layer(bar_window, gls.Layer.BOTTOM)

def setup_top_edge(ushell :gtk.Application, bar_window :gtk.Window):
	edge_window = gtk.Window(application=ushell, opacity=0)
	edge_window.set_default_size(width=-1, height=1)
	
	gls.init_for_window(edge_window)
	gls.set_layer(edge_window, gls.Layer.OVERLAY)
	gls.set_anchor(edge_window, gls.Edge.TOP, True)
	gls.set_anchor(edge_window, gls.Edge.LEFT, True)
	gls.set_anchor(edge_window, gls.Edge.RIGHT, True)
	gls.set_exclusive_zone(edge_window, -1)
	gls.set_keyboard_mode(edge_window, gls.KeyboardMode.NONE)
	gls.set_respect_close(edge_window, True)
	
	# when mouse enters edge_window, set the layer of bar_window to overlay, so it will be above fullscreen window
	# and make edge_window transparent to mouse
	def on_pointer_enter(*_):
		gls.set_layer(bar_window, gls.Layer.OVERLAY)
		edge_window.get_surface().set_input_region(cairo.Region())
	pointer_eventctl = gtk.EventControllerMotion()
	pointer_eventctl.connect('enter', on_pointer_enter)
	edge_window.add_controller(pointer_eventctl)
	
	# when pointer leaves bar, set the layer of bar_window back to bottom
	# and make edge_window reactive to mouse again
	def on_pointer_leave(*_):
		gls.set_layer(bar_window, gls.Layer.BOTTOM)
		edge_window.get_surface().set_input_region()
	pointer_eventctl2 = gtk.EventControllerMotion()
	pointer_eventctl2.connect('leave', on_pointer_leave)
	bar_window.add_controller(pointer_eventctl2)
	
	edge_window.present()

def setup_bar(ushell :gtk.Application):
	bar_window = gtk.Window(application=ushell)
	bar_window.set_default_size(width=-1, height=18)
	
	gls.init_for_window(bar_window)
	gls.set_layer(bar_window, gls.Layer.BOTTOM)
	gls.set_anchor(bar_window, gls.Edge.TOP, True)
	gls.set_anchor(bar_window, gls.Edge.LEFT, True)
	gls.set_anchor(bar_window, gls.Edge.RIGHT, True)
	gls.auto_exclusive_zone_enable(bar_window)
	gls.set_keyboard_mode(bar_window, gls.KeyboardMode.NONE)
	gls.set_respect_close(bar_window, True)
	
	super_timer = glib.Timer()
	ushell.get_dbus_connection().signal_subscribe(
		None, "ushell.Ushell", "SuperPress", "/ushell/Ushell", None, gio.DBusSignalFlags.NONE,
		lambda: on_super_press(bar_window, super_timer)
	)
	ushell.get_dbus_connection().signal_subscribe(
		None, "ushell.Ushell", "SuperRelease", "/ushell/Ushell", None, gio.DBusSignalFlags.NONE,
		lambda: on_super_release(bar_window, super_timer)
	)
	
	# click on bar to toggle the main panel
	click_evctl = gtk.GestureClick(button=1, exclusive=True)  # exclusive: only pointer events
	click_evctl.connect(
		'released',
		lambda *_: gio.Subprocess(argv=[
			'dbus-send', '--dest=ushell.Ushell', '/ushell/Ushell', 'ushell.Ushell.PanelToggle'
		])
	)
	bar_window.add_controller(click_evctl)
	
	# click and hold on bar to close all windows in the current workspace
	long_click_evctl = gtk.GestureLongPress(button=1, exclusive=True)
	long_click_evctl.connect(
		'pressed',
		lambda *_: gio.Subprocess(argv=['swaymsg', '[workspace=__focused__] kill'])
	)
	bar_window.add_controller(long_click_evctl)
	
	# right click on bar to go to previous app
	right_click_eventctl = gtk.GestureClick(button=3, exclusive=True)
	right_click_eventctl.connect(
		'pressed',
		lambda *_: gio.Subprocess(argv=[
			'dbus-send', '--dest=ushell.Ushell', '/ushell/Ushell', 'ushell.Ushell.SwappPrevious'
		])
	)
	bar_window.add_controller(right_click_eventctl)
	
	# when there is a fullscreen window, there is no bar to click on
	# so the bar must be revealed whenever the pointer touches the top edge
	setup_top_edge(ushell, bar_window)
	
	# touchscreen gestures
	gio.Subprocess(argv=['sh', '-c',
		"[ -e /dev/input/touchscreen ] && doas lisgd -t 60 -T 60 " +
		"-g '1,UD,T,S,P,dbus-send --dest=ushell.Ushell /ushell/Ushell ushell.Ushell.SuperPress' " +
		"-g '1,UD,T,S,R,dbus-send --dest=ushell.Ushell /ushell/Ushell ushell.Ushell.SuperRelease' " +
		"-g '1,UD,T,L,P,swaymsg \"[workspace=__focused__] kill\"' " +
		"-g '2,UD,T,*,P,dbus-send --dest=ushell.Ushell /ushell/Ushell ushell.Ushell.SwappPrevious'" +
		"-g '1,ULDR,T,*,P,dbus-send --dest=ushell.Ushell /ushell/Ushell ushell.Ushell.PanelToggleNotifications" +
		"-g '1,URDL,T,*,P,dbus-send --dest=ushell.Ushell /ushell/Ushell ushell.Ushell.PanelToggleSystem"
	])
	
	bar_window.set_child(gtk.CenterBox(
		start_widget=notifications_bar(),
		end_widget=status_bar(),
		margin_start=2,
		margin_end=2
	))
	
	bar_window.present()
