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
[Blog post about bootstrapping by Amy Hanlon.](http://mathamy.com/import-accio-bootstrapping-python-grammar.html)

Below steps as an example use the case of replacing `assert` with `potwierdz`.

1. Introduce change as an alternative syntax in `Grammar/python.gram`:
    
    Old:
    ```gram
    simple_stmt[stmt_ty] (memo):
        ...
        | &'assert' assert_stmt
    ...
    assert_stmt[stmt_ty]: 'assert' a=expression b=[',' z=expression { z }] { _PyAST_Assert(a, b, EXTRA) }
    ```

    New:
    ```gram
    simple_stmt[stmt_ty] (memo):
        ...
        | &('assert' | 'potwierdz') assert_stmt
    ...
    assert_stmt[stmt_ty]: ('assert' | 'potwierdz') a=expression b=[',' z=expression { z }] { _PyAST_Assert(a, b, EXTRA) }
    ```

2. Regenerate parser:

    ```
    PCbuild/build.bat --regen
    ```

3. Build:

    ```
    PCbuild/build.bat -r
    ```

4. Copy the build and dependencies:

    ```
    cp PCbuild/amd64/python*.exe PCbuild/amd64/*.dll PCbuild/amd64/*.pyd python-for-build/
    cp -r Lib python-for-build/Lib
    ```

5. Configure environment to use the "modified" Python instead of the default one:

    ```
    cd python-for-build
    export PATH=`pwd`:$PATH
    ```

6. Update `Grammar/python.gram` to have only the new syntax:

    Old:
    ```gram
    simple_stmt[stmt_ty] (memo):
        ...
        | &('assert' | 'potwierdz') assert_stmt
    ...
    assert_stmt[stmt_ty]: ('assert' | 'potwierdz') a=expression b=[',' z=expression { z }] { _PyAST_Assert(a, b, EXTRA) }
    ```

    New:
    ```gram
    simple_stmt[stmt_ty] (memo):
        ...
        | &'potwierdz' assert_stmt
    ...
    assert_stmt[stmt_ty]: 'potwierdz' a=expression b=[',' z=expression { z }] { _PyAST_Assert(a, b, EXTRA) }
    ```

7. Regenerate parser:

    ```
    PCbuild/build.bat --regen
    ```

8. Update packages at `Lib` with the new syntax.

9. Build:

    ```
    PCbuild/build.bat -r
    ```