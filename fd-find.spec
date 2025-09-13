%global debug_package %{nil}

Name:		fd-find
Version:	10.3.0
Release:	1
Source0:	https://github.com/sharkdp/fd/archive/v%{version}/fd-%{version}.tar.gz
Source1:	fd-%{version}-vendor.tar.gz
Summary:	A simple, fast and user-friendly alternative to 'find'
URL:		https://github.com/sharkdp/fd
License:	Apache-2.0 MIT
Group:		Terminal/Utility
BuildRequires:	cargo

%description
fd is a program to find entries in your filesystem. It is a simple, fast and user-friendly alternative to find. While it does not aim to support all of find's powerful functionality, it provides sensible (opinionated) defaults for a majority of use cases.

%prep
%autosetup -p1 -n fd-%{version}
tar zxf %{S:1}
mkdir -p .cargo
cat >> .cargo/config.toml << EOF
[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "vendor"
EOF
%build
cargo build --release --frozen
./target/release/fd --gen-completions bash > fd.bash
./target/release/fd --gen-completions fish > fd.fish
./target/release/fd --gen-completions zsh > fd.zsh

%install
install -Dpm755 target/release/fd %{buildroot}%{_bindir}/fd
install -Dpm 644 doc/fd.1 -t %{buildroot}/%{_mandir}/man1/

install -Dpm 0644 fd.bash %{buildroot}/%{_datadir}/bash-completions/completions/fd.bash
install -Dpm 0644 fd.fish %{buildroot}/%{_datadir}/fish-completions/completions/fd.fish
install -Dpm 0644 fd.zsh %{buildroot}/%{_datadir}/zsh-completions/completions/_fd

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%doc CHANGELOG.md
%doc CONTRIBUTING.md
%doc README.md
%{_bindir}/fd
%{_mandir}/man1/fd.1*
%{_datadir}/zsh-completions/completions/_fd
%{_datadir}/fish-completions/completions/fd.fish
%{_datadir}/bash-completions/completions/fd.bash

