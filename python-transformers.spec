Name:		python-transformers
Version:	5.26.0
Release:	1
Summary:	State-of-the-art Machine Learning for PyTorch
License:	Apache-2.0
Group:		Development/Python
URL:		https://github.com/huggingface/transformers
Source0:	https://files.pythonhosted.org/packages/source/t/transformers/transformers-%{version}.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Transformers provides APIs and tools to easily download and train
state-of-the-art pretrained models for text, vision, audio and
multimodal tasks.

%prep -a
# 5.26 lists the hub-kernel loader in install_requires. Imports are
# guarded by is_kernels_available(). The module is a maturin extension
# with a git-pinned hf-hub crate and needs maturin >= 1.16, which cooker
# does not have, so it stays optional.
sed -i '/deps\["kernels"\],/d' setup.py

%files
%doc README.md
%license LICENSE
%{_bindir}/transformers
%{py_sitedir}/transformers
%{py_sitedir}/transformers-*.*-info
