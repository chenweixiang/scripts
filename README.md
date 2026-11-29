# scripts

This repo contains useful scripts under Linux environment:

* Configure of useful tools, such as, bash, vim, git and mutt;
* Useful scripts witten by bash, python, perl, awk, sed and etc.

Clone it to `~/scripts`, since some scripts and the git aliases in `conf.git-config` refer to this path.

## Requirements

* bash, GNU coreutils, GNU findutils, GNU sed
* Python 3 (`rename_multimedia_files.py` also needs `exifread`, `python-dateutil` and `exiftool`)
* Graphviz (`linux_kernel_releases.py`), xrandr (`set_resolution.sh`)
* ClearCase client `cleartool` (`clearcase-ls-commit*`)

## Configuration files

| File | Description |
| --- | --- |
| `conf.shell.bashrc` / `conf.shell.zshrc` / `conf.shell.cshrc` | Shell configuration |
| `conf.git-config` | Git configuration and aliases |
| `conf.git-completion.{bash,zsh,tcsh}` | Git completion (from upstream git) |
| `conf.vimrc` | Vim configuration |

## Scripts

| Script | Description |
| --- | --- |
| `astyle-formatter.sh` | Format C/C++ source with Artistic Style (`astyle` is the bundled binary, use option `-c`) |
| `checkpatch-staging.sh` | Run `checkpatch.pl` on each directory of `drivers/staging` |
| `check_duplicate_files.py` | Find duplicated files (size, SHA-256, then byte comparison) |
| `find_duplicate_files.sh` | Find duplicated files with shell tools |
| `find_file.py` | Find files/directories by name and print their paths |
| `gen_sha256sum.py` | Generate a checksum list that can be verified by `sha256sum -c` |
| `gen_regular_expression.py` | Expand a pattern such as `a[1-3]b` into a list of strings |
| `rename_multimedia_files.py` | Copy photos/videos/audios to a new directory, named by shooting time |
| `remove_last_extension_recursive.py` | Remove the last extension of all files (use `-n` to preview) |
| `git-archive.sh`, `git-dt.sh`, `git-ls.sh` | Helpers behind git aliases `sar`, `sdt`, `sls` |
| `clearcase-ls-commit.sh`, `clearcase-ls-commit-helper.py` | Print information of a ClearCase commit label |
| `linux_kernel_releases.py` | Draw the relationship between linux kernel branches and tags |
| `update_repo.sh` | Update local copies of the listed repos |
| `dmesg_msg_save.sh`, `dmesg_msg_diff.sh` | Save `dmesg` per level and diff the results of two kernels |
| `replace-tab-rm-tail-spaces.sh`, `rm-tail-ctrl-M.sh` | Clean up whitespace / CR in source files (in place) |
| `adjust_display_brightness.sh`, `set_resolution.sh` | Display settings (Linux) |
| `virtual_wifi.bat` | Windows virtual Wi-Fi (hosted network) helper. SSID/password are asked at run time |

Run a script with `-h` (or without arguments) to see its usage.
