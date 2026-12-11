Name: thin-send-recv
Version: 1.1.4
Release: 1
Summary: send and receive for LVM thin volumes
License: GPLv3+
Group: Applications/System

Requires: /usr/sbin/lvs
Requires: /usr/sbin/thin_dump
Requires: /usr/sbin/thin_delta
Requires: /bin/sh

# rpm on SLES 12 does not define %%make_build
%{!?make_build: %global make_build make %{?_smp_mflags}}

Source0: %{name}-%{version}.tar.gz
BuildRoot: %{_tmppath}/%{name}-%{version}-root
BuildRequires: flex make gcc

%description
thin_send serializes a thin volume into a stream. It is more efficient than
dd by only sending allocated data blocks. (In contrast a stream produced by
dd contains lots of zeroes for all not allocated blocks). thin_recv decodes
that stream and applies it to a thin volume.
Thins_send can also create a stream that contains only the blocks modified
by a snapshot or between two snapshots.

%prep
%setup -q -n %{name}-%{version}

%build
%make_build

%install
make install DESTDIR=$RPM_BUILD_ROOT

%files
%defattr(-,root,root,-)
%doc README.md
%{_bindir}/*

%changelog
* Fri Dec 11 2026 Philipp Reisner <philipp.reisner@linbit.com> - 1.1.4-1
- thin_send: clamp the last chunk to the size of the device
- thin_recv: fix discards when the target's chunk size is larger than the source's
- thin_recv: discard partial chunks that contain only zeroes
- tests: run with the C locale, ship all tests in the tarball
- rpm: fix the build on SLES 12

* Wed Jan 08 2025 Moritz Wanzenböck <moritz.wanzenboeck@linbit.com> - 1.1.3-1
- fix lock file creation not setting permission bits
- fix RPM build instructions

* Fri Jul 19 2024 Roland Kammerer <roland.kammerer@linbit.com> - 1.1.2-1
- ci: test with ASAN and UBSAN enabled
- parse thin_dump metadata in new format

* Thu May 23 2024 Roland Kammerer <roland.kammerer@linbit.com> - 1.1.1-1
- Add backward compat to receive previous format
- allow to --accept-stream-format=auto|1.0|1.1
- fix wording in readme

* Fri Apr 19 2024 Lars Ellenberg <lars.ellenberg@linbit.com> - 1.1.0-1
- bump magic, stream format change
- detect incomplete streams

* Wed Mar 30 2022 Roland Kammerer <roland.kammerer@linbit.com> - 1.0.2-1
- Abort if argv is not present or empty
- fix support for fstrim/discard/unmap/deallocate

* Tue Feb 15 2022 Philipp Reisner <philipp.reisner@linbit.com> - 1.0.1-1
- fix handling of data chunks larger 16GiB

* Tue Nov 23 2021 Philipp Reisner <philipp.reisner@linbit.com> - 1.0-1
- activation flags, signals, tests

* Thu Sep 10 2020 Robert Altnoeder <robert.altnoeder@linbit.com> - 0.24-1
- Workaround for external LVM commands race condition

* Wed Aug 05 2020 Roland Kammerer <roland.kammerer@linbit.com> - 0.23-1
- New upstream release

* Fri Jul 24 2020 Philipp Reisner <philipp.reisner@linbit.com> - 0.22-1
- Splice always.

* Tue Dec 17 2019 Philipp Reisner <philipp.reisner@linbit.com> - 0.11-1
- Initial build.

