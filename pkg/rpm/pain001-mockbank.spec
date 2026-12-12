# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
Name:           pain001-mockbank
Version:        0.0.98
Release:        1%{?dist}
Summary:        Synthetic SFTP payment acknowledgements for integration tests
License:        Apache-2.0 OR MIT
URL:            https://github.com/sebastienrousseau/pain001-mockbank
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  python3-devel >= 3.11
BuildRequires:  python3-poetry-core

%description
Authenticated, bounded SFTP service that answers synthetic ISO 20022 pain.001
and pain.008 uploads with configurable pain.002 acknowledgements.

%prep
%autosetup

%build
%pyproject_wheel
python3 scripts/generate_cli_assets.py

%install
%pyproject_install
install -Dpm 0644 build/man/pain001-mockbank.1 %{buildroot}%{_mandir}/man1/pain001-mockbank.1

%files
%license LICENSE LICENSE-APACHE LICENSE-MIT
%doc README.md
%{_bindir}/pain001-mockbank
%{_mandir}/man1/pain001-mockbank.1*
%{python3_sitelib}/pain001_mockbank*
