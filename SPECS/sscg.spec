%global provider        github
%global provider_tld    com
%global project         sgallagher
%global repo            sscg
# RU: https://github.com/sgallagher/sscg
# EN: https://github.com/sgallagher/sscg
%global provider_prefix %{provider}.%{provider_tld}/%{project}/%{repo}
%global import_path     %{provider_prefix}

%{!?meson_test:%global meson_test %{__meson} test -C %{_vpath_builddir} --num-processes %{_smp_build_ncpus} --print-errorlogs}

Name:           sscg
Version:        3.0.8
Release:        1%{?dist}
Summary:        Simple SSL certificate generator
Summary(ru):    Простой генератор SSL-сертификатов

License:        GPL-3.0-or-later WITH cryptsetup-OpenSSL-exception
URL:            https://%{provider_prefix}
Source0:        https://github.com/sgallagher/sscg/archive/refs/tags/sscg-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  help2man
BuildRequires:  ding-libs-devel
BuildRequires:  libtalloc-devel
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  openssl
BuildRequires:  openssl-devel
BuildRequires:  popt-devel

%description
SSCG (Simple Signed Certificate Generator) is a tool for quickly generating
self-signed X.509/TLS certificates and a private CA for development and testing
without dealing with complex OpenSSL commands.

%description -l ru
SSCG (Simple Signed Certificate Generator) — утилита для быстрой генерации
самоподписанных X.509/TLS сертификатов и собственного центра сертификации (CA)
для разработки и тестирования без сложных команд OpenSSL.

%prep
%autosetup -p1 -n sscg-sscg-%{version}

%build
%meson
%meson_build

%install
%meson_install

%check
%meson_test -t 10

%files
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_mandir}/man8/%{name}.8*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 3.0.8-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
