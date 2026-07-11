%global tl_name pgfplotsthemebeamer
%global tl_revision 71954

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2
Release:	%{tl_revision}.1
Summary:	Use colours from the current beamer theme in pgfplots
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/pgfplotsthemebeamer
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pgfplotsthemebeamer.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pgfplotsthemebeamer.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(beamer)
Requires:	texlive(pgfopts)
Requires:	texlive(pgfplots)
Requires:	texlive(tools)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
A LaTeX package for using colours from the current beamer theme in
pgfplots diagrams.

