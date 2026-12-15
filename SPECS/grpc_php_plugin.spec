%global debug_package %{nil}

# Turn off strip'ng of binaries
%global __strip /bin/true

Name:           grpc_php_plugin
Version:        1.86.1
Release:        1%{?dist}
Summary:        A PHP plugin for the C based gRPC protoc command
License:        Apache-2.0
URL:            https://github.com/grpc/grpc
BuildRequires:  git cmake
# Bundled abseil requires GCC >= 10; el8 ships GCC 8.5
%if 0%{?rhel} == 8
BuildRequires:  gcc-toolset-13-gcc-c++
%endif

%description
%{summary}.

%prep
git clone -b v%{version} --depth 1 https://github.com/grpc/grpc grpc
cd grpc
git submodule update --init
# GCC 14 (el10, x86-64-v3 => __BMI2__) forbids including <bmi2intrin.h> directly
sed -i 's|#include <bmi2intrin.h>|#include <immintrin.h>|' third_party/abseil-cpp/absl/container/internal/raw_hash_set.h

%build
%if 0%{?rhel} == 8
source /opt/rh/gcc-toolset-13/enable
%endif
mkdir -p grpc/cmake/build
cd grpc/cmake/build
cmake ../..

make protoc grpc_php_plugin

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}/usr/bin
cp grpc/cmake/build/%{name} %{buildroot}/usr/bin/
chmod +x %{buildroot}/usr/bin/%{name}

%clean
rm -rf %{buildroot}

%files
%defattr(-,root,root,-)
/usr/bin/%{name}

%changelog
* Tue Dec 15 2026 Jamie Curnow <jc@jc21.com> - 1.86.1-1
- v1.86.1

* Tue Dec 1 2026 Jamie Curnow <jc@jc21.com> - 1.86.0-1
- v1.86.0

* Mon Nov 23 2026 Jamie Curnow <jc@jc21.com> - 1.85.4-1
- v1.85.4

* Wed Nov 18 2026 Jamie Curnow <jc@jc21.com> - 1.85.3-1
- v1.85.3

* Thu Nov 12 2026 Jamie Curnow <jc@jc21.com> - 1.85.2-1
- v1.85.2

* Tue Nov 3 2026 Jamie Curnow <jc@jc21.com> - 1.85.1-1
- v1.85.1

* Fri Sep 11 2026 Jamie Curnow <jc@jc21.com> - 1.84.0-1
- v1.84.0

* Fri Aug 28 2026 Jamie Curnow <jc@jc21.com> - 1.83.1-1
- v1.83.1

* Thu Jul 23 2026 Jamie Curnow <jc@jc21.com> - 1.83.0-1
- v1.83.0

* Thu Jul 9 2026 Jamie Curnow <jc@jc21.com> - 1.82.1-1
- v1.82.1

* Fri Jul 3 2026 Jamie Curnow <jc@jc21.com> - 1.82.0-1
- v1.82.0

* Tue Jun 9 2026 Jamie Curnow <jc@jc21.com> - 1.81.1-1
- v1.81.1

* Sat May 30 2026 Jamie Curnow <jc@jc21.com> - 1.81.0-1
- v1.81.0

* Fri Mar 27 2026 Jamie Curnow <jc@jc21.com> - 1.80.0-1
- v1.80.0

* Fri Feb 20 2026 Jamie Curnow <jc@jc21.com> - 1.78.1-1
- v1.78.1

* Thu Feb 5 2026 Jamie Curnow <jc@jc21.com> - 1.78.0-1
- v1.78.0

* Tue Oct 21 2025 Jamie Curnow <jc@jc21.com> - 1.76.0-1
- v1.76.0

* Tue Sep 30 2025 Jamie Curnow <jc@jc21.com> - 1.75.1-1
- v1.75.1

* Tue Sep 16 2025 Jamie Curnow <jc@jc21.com> - 1.75.0-1
- v1.75.0

* Thu Aug 7 2025 Jamie Curnow <jc@jc21.com> - 1.74.1-1
- v1.74.1

* Fri Jul 25 2025 Jamie Curnow <jc@jc21.com> - 1.74.0-1
- v1.74.0

* Thu Jun 26 2025 Jamie Curnow <jc@jc21.com> - 1.73.1-1
- v1.73.1

* Thu Jun 12 2025 Jamie Curnow <jc@jc21.com> - 1.73.0-1
- v1.73.0

* Mon Jun 2 2025 Jamie Curnow <jc@jc21.com> - 1.72.1-1
- v1.72.1

* Thu Apr 24 2025 Jamie Curnow <jc@jc21.com> - 1.72.0-1
- v1.72.0

* Thu Apr 24 2025 Jamie Curnow <jc@jc21.com> - 1.71.1-1
- v1.71.1

* Sat Mar 8 2025 Jamie Curnow <jc@jc21.com> - 1.71.0-1
- v1.71.0

* Mon Feb 24 2025 Jamie Curnow <jc@jc21.com> - 1.70.1-1
- v1.70.1

