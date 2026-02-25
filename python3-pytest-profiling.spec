#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Profiling plugin for pytest
Summary(pl.UTF-8):	Wtyczka profilująca dla pytesta
Name:		python3-pytest-profiling
Version:	1.8.1
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/pytest-profiling/
Source0:	https://files.pythonhosted.org/packages/source/p/pytest-profiling/pytest-profiling-%{version}.tar.gz
# Source0-md5:	c995e28f9ce827d8ecf3dbeb2db02d52
URL:		https://pypi.org/project/pytest-profiling/
BuildRequires:	python3-modules >= 1:3.6
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-gprof2dot
BuildRequires:	python3-pytest
BuildRequires:	python3-pytest-virtualenv
BuildRequires:	python3-six
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.6
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Profiling plugin for pytest, with tabular and heat graph output.

%description -l pl.UTF-8
Wtyczka profilująca dla pytesta z wyjściem w postaci tabeli i grafu
cieplnego.

%prep
%setup -q -n pytest-profiling-%{version}

%build
%py3_build

%if %{with tests}
# tests/integration require network for virtualenv population
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_profiling \
%{__python3} -m pytest tests/unit
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.md LICENSE README.md
%{py3_sitescriptdir}/pytest_profiling.py
%{py3_sitescriptdir}/__pycache__/pytest_profiling.cpython-*.py[co]
%{py3_sitescriptdir}/pytest_profiling-%{version}-py*.egg-info
