Summary:	Irish dictionary for aspell
Summary(pl.UTF-8):	Słownik irlandzki dla aspella
Name:		aspell-ga
Version:	5.1
%define	subv	0
Release:	1
Epoch:		1
License:	GPL v2+
Group:		Applications/Text
Source0:	https://github.com/kscanne/gaelspell/releases/download/v%{version}/aspell5-ga-%{version}-%{subv}.tar.bz2
# Source0-md5:	09df21a9384799d85e8afe58b0bd8daa
URL:		https://cadhan.com/gaelspell/
# first release with dictionary hashes independent of size_t
BuildRequires:	aspell >= 3:0.60.8.3-2
BuildRequires:	which
Requires:	aspell >= 3:0.60.8.3-2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Irish dictionary (i.e. word list) for aspell.

%description -l pl.UTF-8
Słownik irlandzki (lista słów) dla aspella.

%prep
%setup -q -n aspell5-ga-%{version}-%{subv}

%build
# note: configure is not autoconf-generated
./configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc Copyright README doc/ChangeLog
%{_prefix}/lib/aspell/ga.*
%{_prefix}/lib/aspell/gaeilge.alias
%{_prefix}/lib/aspell/irish.alias
%{_datadir}/aspell/ga.dat
%{_datadir}/aspell/ga_phonet.dat
