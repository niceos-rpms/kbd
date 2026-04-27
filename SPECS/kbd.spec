Name:           kbd
Version:        2.8.0
Release:        1%{?dist}
Summary:        Utilities for configuring and managing keyboards
Summary(ru):    Утилиты для настройки и управления клавиатурой
License:        GPL-2.0-or-later
URL:            https://kbd-project.org/
Source0:        https://www.kernel.org/pub/linux/utils/kbd/kbd-%{version}.tar.xz
Patch0:         https://www.linuxfromscratch.org/patches/lfs/development/kbd-2.8.0-backspace-1.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  check-devel

Conflicts:      toybox < 0.8.2-2

Provides:       kbd-misc = %{version}-%{release}
Provides:       kbd-legacy = %{version}-%{release}

%description
The kbd package provides tools for managing keyboard layouts and console fonts
on Linux systems. It includes utilities for loading and saving keymaps, as well
as configuring console fonts and related settings.

%description -l ru
Пакет kbd содержит утилиты для управления клавиатурными раскладками и
консольными шрифтами в Linux. Включает программы для загрузки и сохранения
раскладок, а также для настройки консольных шрифтов и связанных параметров.

%prep
%autosetup -p1

%build
sed -i '/RESIZECONS_PROGS=/s/yes/no/' configure
sed -i 's/resizecons.8 //' docs/man/man8/Makefile.in
%configure \
    --disable-silent-rules
%make_build

%install
%make_install %{?_smp_mflags}
install -vdm 755 %{buildroot}%{_docdir}/%{name}-%{version}
cp -R -v docs/doc/* %{buildroot}%{_docdir}/%{name}-%{version}
rm -f %{buildroot}%{_docdir}/%{name}-%{version}/kbd.FAQ*

cat >> %{buildroot}%{_sysconfdir}/vconsole.conf <<- "EOF"
FONT=LatArCyrHeb-16
EOF

%find_lang %{name}

%check
make %{?_smp_mflags} check

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.lang
%defattr(-,root,root,-)
%{_bindir}/*
%{_datadir}/consolefonts/*
%{_datadir}/consoletrans/*
%{_datadir}/keymaps/*
%{_datadir}/unimaps/*
%{_docdir}/%{name}-%{version}/*
%{_mandir}/*/*
%config(noreplace) %{_sysconfdir}/vconsole.conf
%config(noreplace) %{_sysconfdir}/pam.d/vlock

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.8.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
