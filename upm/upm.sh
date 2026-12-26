#!/usr/bin/env sh
set -e

# notifications: error, update process, update finished

# inhibit suspend/shutdown during operations
# https://systemd.io/INHIBITOR_LOCKS/

# packages from unofficial sources will be installed to /usr/local
# and their executables are sandboxed using bubblewrap
# https://wiki.archlinux.org/title/Bubblewrap
# https://bxt.rs/blog/easy-sandboxing-on-linux-with-bubblewrap/
# https://sloonz.github.io/posts/sandboxing-2/

# https://github.com/chimera-linux/cports/blob/master/Usage.md
# https://github.com/chimera-linux/cports/blob/master/Packaging.md

# clang cross'compilation
# bootstraping and cross compilation
# https://www.linuxfromscratch.org/lfs/view/stable/
# https://t2sde.org/handbook/html/index.html
# https://buildroot.org/downloads/manual/manual.html
# https://github.com/glasnostlinux/glasnost
# https://github.com/iglunix
# https://github.com/oasislinux/oasis
# https://mcilloni.ovh/2021/02/09/cxx-cross-clang/
# https://libcxx.llvm.org/

# if gn_namespace is revoked try the alternative ones from .data/gnunet/$gn_namespace
# also print a warning

# atomic updates
# create a BTRFS subvolume for new /usr
# create a new sdboot entry file with new kernel and initramfs and usrflags=

# reproducible builds
# during building, a .bdep file will be created that contains all the build dependencies and their versions,
# 	in the order mentioned in the .upm file
# this file can be used to reproduce the build
# the built files then will be compared (using the CHK of files in gnunet),
# 	and if there is any incompatabilities, the user will be notified
# use gnunet-directory to get CHK of the files in official gnunet namespace
# use gnunet-publish --simulate-only to obtain the CHK of built files
# https://stagex.tools/

[ -z "$ARCH" ] && ARCH="$(uname --machine)"

# upm run as normal user
# https://gitlab.nura.eco/nura/coldbrew
if [ "$(id -u)" = 0 ]; then
	state_dir="$UPM_ROOT"/var/lib
	cache_dir="$UPM_ROOT"/var/cache
else
	state_dir="$XDG_STATE_HOME"
	[ -z "$state_dir" ] && state_dir="$HOME"/.local/state
	cache_dir="$XDG_CACHE_HOME"
	[ -z "$cache_dir" ] && cache_dir="$HOME"/.cache
fi

# ensure single instance for mutating operations
ensure_single_instance() {
	[ -e /tmp/lock.upm ] && {
		# ask user if she wants to remove the lock, and exit if not
		exit
	}
	trap "trap - EXIT; rm /tmp/lock.upm" EXIT INT TERM QUIT HUP PIPE
	touch /tmp/lock.upm
}

upm_download() {
	ensure_single_instance
	# download source packages into "$cache_dir"/upm/pkgs-src/<pkg-name>/
	# download built packages into  "$cache_dir"/upm/pkgs-built/<pkg-name>/
}

upm_build() {
	ensure_single_instance
	# search for ".upm" in "$project_dir"
	# the first one found, plus those sibling directories containing a .upm, are the packages to be built
	
	# if cbuild container duplicates package files, implement a container builder that hardlinks required files from host
}

upm_del() {
	ensure_single_instance
	# if 'test "$(id -u)" = 0'
	# exit if package_name is: acpid bash bluez chrony dash dbus dte eudev fwupd gnunet systemd-boot linux netman dinit
	# 	upm tz util-linux
	# warn if package_name is sway, swapps, termulator, or uni
}

upm_update() {
	ensure_single_instance
	apk update
	apk upgrade
	# if interactive, and fwupd has updates available, ask user whether to update firmware
	# boot'firmware updates need special care
	# unless there is a read'only backup, firmware update is not a good idea
	# so warn and ask the user if she wants the update
	# fwupdmgr get-devices
	# fwupdmgr refresh
	# fwupdmgr get-updates
	# fwupdmgr update
}

upm_autoupdate() {
	ensure_single_instance
	
	# exit if system runiing time is less then 5 min
	
	[ -e /sys/class/power_supply/BAT0 ] &&
			[ "$(cat /sys/class/power_supply/BAT0/status)" = Discharging ] &&
			[ "$(cat /sys/class/power_supply/BAT0/capacity)" -lt 30 ] &&
			# watch cat /sys/class/power_supply/BAT0/status and when it's Charging, continue
		
	# if net is down, wait for it to get up
	
	# do not run autoupdate on metered connection
	metered_connection=true
	while [ $metered_connection = true ]; do
		case nmcli --terse --field METERED general in
			yes*)
				# wait for network change
				;;
			*) metered_connection = false ;;
		esac
	done
	
	elogind-inhibit --what="sleep:shutdown" --why="system update in progress" upm update
}

upm_publish() {
	# keep two versions in repo
	
	# <pkg-name>-<version>
	
	# cross'built the package for all architectures mentioned in "$state_dir/upm.conf" (value of "arch" entry),
	# and put the results in in "~/./upm/builds/<arch>/"
	# in ".upm" scripts we can use "$carch" variable when cross'building
	# "$carch" is an empty string when not cross'building
}

# a package is made of the content of a directory containg a 0.upm file
# or a <pkg-name>.upm file and all its sibling files and directories named <pkg-name> or <pkg-name>.*
	
# upm will search for upm files in the project directory and the first level of sub'directories

case $1 in
add) apk add $2 ;;
del) apk del $2 ;;
update)	upm_update ;;
find) apk search $2 ;;
*)
	echo "usage guide:"
	echo "	upm build [<project-path>]"
	echo "	upm build [<gnunet-namespace>] <package-name>"
	echo "	upm add [<gnunet-namespace>] <package-name>"
	echo "	upm del [<gnunet-namespace>] <package-name>"
	echo "	upm update"
	echo "	upm find"
	echo "	upm findapp"
	echo "	upm mkinst [<device-name>] [x86_64|aarch64|riscv64]"
	echo "	upm publish"
	;;
esac
