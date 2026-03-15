# Development Notes for CPyLang (for Python 3.12)

## Local Development Environment Setup Notes

- Visual Studio Community 2026 (version 18.4.0)
    - Python Development Workload with Python native development tools
    - Desktop Development with C++ with (most importantly) MSVC build tools and MSVC v143
- Ensure `msbuild.rsp` lives in `PCbuild`:
```rsp
/p:PlatformToolset=v143
/p:WindowsTargetPlatformVersion=10.0.22621.0
```
Note: `WindowsTargetPlatformVersion` must correspond to the version of Windows SDK installed.

I had some errors installing just the VSC 2026 (the `build.bat` was not detecting MSVC v143) so it might be worth installing the 2022 version just to get the setup tools right.

## Introducing Changes

General guidelines can be found on the official [internal docs](https://github.com/python/cpython/blob/main/InternalDocs/changing_grammar.md).