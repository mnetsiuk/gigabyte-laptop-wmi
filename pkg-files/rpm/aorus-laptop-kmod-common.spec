Name:       aorus-laptop-kmod-common

Version:        0.2.0
Release:        1%{?dist}
Summary:        Common file for aorus-laptop drivers
License:        GPL
URL:            https://github.com/tangalbert919/gigabyte-laptop-wmi

Requires:       aorus-laptop-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       aorus-laptop-kmod-common = %{?epoch:%{epoch}:}%{version}

%description
Common package for aorus-laptop drivers. Empty: the module loads through its WMI alias.

%files

%changelog
