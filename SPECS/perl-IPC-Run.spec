Name:           perl-IPC-Run
Version:        20231003.0
Release:        1%{?dist}
Summary:        Perl module for running and interacting with subprocesses
Summary(ru):    Модуль Perl для выполнения и взаимодействия с подпроцессами
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/pod/IPC::Run
Source0:        https://cpan.metacpan.org/authors/id/T/TO/TODDR/IPC-Run-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  perl

Requires:       perl

%description
IPC::Run provides a Perl interface for starting external programs and interacting with them. It supports capturing
stdout/stderr, feeding stdin, and coordinating multiple processes, including patterns useful for asynchronous and
high-throughput workflows.

%description -l ru
IPC::Run предоставляет интерфейс Perl для запуска внешних программ и взаимодействия с ними. Модуль позволяет
захватывать stdout/stderr, подавать данные на stdin и координировать несколько процессов, включая сценарии для
асинхронной работы и высокой производительности.

%prep
%autosetup -n IPC-Run-%{version}

# Remove Windows-only features that could add unnecessary dependencies
rm -f lib/IPC/Run/Win32*
sed -i -e '/^lib\/IPC\/Run\/Win32.*/d' MANIFEST
rm -f t/win32_*
sed -i -e '/^t\/win32_.*/d' MANIFEST

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
make %{?_smp_mflags} install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist

%check
make %{?_smp_mflags} test

%files -f %{name}.files

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 20231003.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
